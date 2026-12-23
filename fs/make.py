"""Render one Finance Explained video from items.json.

    python -m fs.make scam-01 [--rough]        # --rough: stand-in voice (layout preview, no Kokoro)

The page fs/stage.html is drawn by headless Chrome through Playwright, one screenshot per frame; FFmpeg joins them
with the narration (fs/voice.py), a few sound effects and an original background track (bk/music.py, composed by
code, nothing sampled), loudness-normalized to -14 LUFS.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import tempfile
import zlib
from pathlib import Path

import numpy as np
import soundfile as sf

from bk import music, sound
from fs.items import get

ROOT = Path(__file__).resolve().parent.parent
STAGE = Path(__file__).resolve().parent / "stage.html"
OUT = ROOT / "out"
FPS, W, H, SR = 30, 1080, 1920, sound.SR
LEAD_IN, GAP, TAIL, COVER_TAIL = 0.15, 0.22, 1.6, 0.5
SAFE = {"head": 245, "top": 230, "bottom": 1600, "left": 50, "right": 1030, "low_from": 1100, "low_right": 910}
STYLES = ["lofi", "ambient", "pop", "house"]
POP_KINDS = ("msg", "row", "item", "step", "note", "left", "right", "total")


def track_for(it: dict) -> str:
    if it.get("music"):
        return it["music"]
    return music.pick(zlib.crc32(it["id"].encode()), styles=it.get("music_styles", STYLES))


def load(path: Path) -> np.ndarray:
    v, sr = sf.read(path, dtype="float32")
    v = v if v.ndim == 1 else v.mean(axis=1)
    if sr != SR:
        v = np.interp(np.arange(0, len(v), sr / SR), np.arange(len(v)), v).astype(np.float32)
    return v


def cap_words(cap: str) -> list[dict]:
    out = []
    for tok in re.findall(r"\*[^*]+\*|\S+", cap):
        acc = tok.startswith("*")
        for w in (tok.strip("*").split() if acc else [tok]):
            out.append({"w": w, "acc": acc})
    return out


def time_words(cap: str, start: float, voice: np.ndarray) -> list[dict]:
    """Each caption word lands at the same share of the voiced time as its share of the caption's letters."""
    out = cap_words(cap)
    frame = int(SR * 0.02)
    env = np.array([np.abs(voice[i:i + frame]).mean() for i in range(0, max(1, len(voice)), frame)])
    voiced = env > max(0.01, env.max() * 0.08)
    cum = np.cumsum(voiced) / max(1, voiced.sum())
    weights = np.array([len(w["w"]) + 1 for w in out], float)
    edges = np.concatenate([[0], np.cumsum(weights) / weights.sum()])[:-1]
    for w, e in zip(out, edges):
        w["t"] = round(start + int(np.searchsorted(cum, e * 0.97)) * 0.02, 3)
    return out


def chunks(words: list[dict], end: float, size: int = 4) -> list[dict]:
    """Caption chunks of up to `size` words, breaking after punctuation."""
    groups, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= size or re.search(r"[.,!?:;]$", w["w"]):
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    k = 1
    while k < len(groups):  # never leave one word alone when it fits with its neighbor
        if (len(groups[k]) == 1 or len(groups[k - 1]) == 1) and len(groups[k]) + len(groups[k - 1]) <= size + 1:
            groups[k - 1:k + 1] = [groups[k - 1] + groups[k]]
        else:
            k += 1
    out = []
    for k, g in enumerate(groups):
        t1 = groups[k + 1][0]["t"] if k + 1 < len(groups) else end
        out.append({"t0": g[0]["t"], "t1": t1, "words": g})
    return out


def find_word(words: list[dict], key: str) -> float | None:
    key = key.lower()
    for w in words:
        if key in re.sub(r"[^a-z0-9$%.,]", "", w["w"].lower()):
            return w["t"]
    return None


def timeline(it: dict, voices: list[np.ndarray], track: str) -> dict:
    if it["format"] == "bet":
        from fs import bet
        return bet.timeline(it, voices, track)
    return cards_timeline(it, voices, track)


def cards_timeline(it: dict, voices: list[np.ndarray], track: str) -> dict:
    half = 60 / music.bpm(track) / 2
    t, beats = LEAD_IN, []
    for b, v in zip(it["beats"], voices):
        start = round(float(np.ceil(t / half - 1e-6) * half), 3) if beats else LEAD_IN
        end = start + len(v) / SR
        ws = time_words(b.get("cap", b["say"]), start, v)
        beats.append({"start": start, "end": round(end, 3), "scene": b["scene"], "add": b.get("add", []), "words": ws,
                      "pause": b.get("pause", 0)})
        t = end + GAP + b.get("pause", 0)
    total = round(beats[-1]["end"] + TAIL, 3)
    for k, b in enumerate(beats):
        nxt = beats[k + 1]["start"] if k + 1 < len(beats) else total
        b["chunks"] = chunks(b["words"], min(nxt, b["end"] + 0.6))
    scenes, order = {}, []
    for k, b in enumerate(beats):
        sid = b["scene"]
        if sid not in scenes:
            scenes[sid] = {"id": sid, "type": it["scenes"][sid]["type"], "cfg": it["scenes"][sid], "els": [],
                           "start": b["start"] - (0.12 if k else 0.15)}
            order.append(sid)
        s = scenes[sid]
        s["end"] = beats[k + 1]["start"] if k + 1 < len(beats) else total
        adds = b["add"]
        span = b["end"] - b["start"]
        for j, e in enumerate(adds):
            if "on" in e:
                at = find_word(b["words"], e["on"])
                if at is None:
                    raise ValueError(f"{it['id']}: no caption word matches on={e['on']!r} in {b['words']}")
            elif "at" in e:
                at = b["start"] + e["at"] * span
            else:
                at = b["start"] + 0.08 + span * j / max(1, len(adds))
            s["els"].append({**e, "t": round(at, 3), "bend": round(b["end"], 3)})
    sc = [scenes[s] for s in order]
    # a scene that comes back later (shown again) keeps one DOM: it's visible from its first to its last beat
    sc[-1]["last"] = True
    return {"series": it.get("series", ""), "for": it.get("for", ""), "beats": beats, "scenes": sc, "total": total}


def soundtrack(it: dict, tl: dict, voices: list[np.ndarray], track: str, path: Path) -> None:
    if it["format"] == "bet":
        from fs import bet
        return bet.soundtrack(it, tl, voices, track, path)
    total = tl["total"] + COVER_TAIL
    n = int(total * SR) + SR
    buf = np.zeros(n, np.float32)
    voiced = np.zeros(n, bool)
    rng = np.random.default_rng(zlib.crc32(it["id"].encode()))

    def add(x, at, gain):
        x = x if x.ndim == 1 else x.mean(axis=1)
        i = int(max(0, at) * SR)
        k = min(len(x), n - i)
        if k > 0:
            buf[i:i + k] += x[:k] * gain

    for b, v in zip(tl["beats"], voices):
        add(v / (np.abs(v).max() or 1) * 0.9, b["start"], 1.0)
        voiced[int(b["start"] * SR): int(b["start"] * SR) + len(v)] = True
    for k, s in enumerate(tl["scenes"]):
        if k:
            add(sound.whoosh(rng, 0.35), s["start"] - 0.1, 0.12)
        for e in s["els"]:
            if any(kind in e for kind in POP_KINDS):
                add(sound.pop(1.0 + 0.05 * (hash(e.get("msg", "")) % 5)), e["t"], 0.16)
            elif "flag" in e or "stamp" in e:
                add(sound.impact(rng), e["t"], 0.32)
            elif "win" in e:
                add(sound.bell(), e["t"], 0.22)
            elif "hl" in e:  # a marker stroke: a short band of noise
                m = rng.standard_normal(int(0.28 * SR)).astype(np.float32) * np.hanning(int(0.28 * SR)).astype(np.float32)
                add(np.convolve(m, np.ones(6) / 6, mode="same"), e["t"], 0.05)
    bed = music.render(track, total)[:n].mean(axis=1)
    duck = np.convolve(np.where(voiced[: len(bed)], 0.32, 1.0), np.ones(4410) / 4410, mode="same")
    buf[: len(bed)] += (bed * duck * 0.16).astype(np.float32)
    buf = buf[: int(total * SR)]
    sf.write(path, buf / (np.abs(buf).max() or 1) * 0.9, SR)


def frames(tl: dict, out_dir: Path, cover_at: float) -> None:
    from playwright.sync_api import sync_playwright
    n = int(tl["total"] * FPS)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H})
        page.goto(STAGE.as_uri())
        page.evaluate("document.fonts.ready")
        page.evaluate("tl => setup(tl)", tl)
        for i in range(n):
            page.evaluate(f"render({i / FPS})")
            page.screenshot(path=str(out_dir / f"{i:05d}.jpg"), type="jpeg", quality=92)
        page.evaluate(f"render({cover_at})")
        page.screenshot(path=str(out_dir / "cover.jpg"), type="jpeg", quality=95)
        browser.close()
    for j in range(int(COVER_TAIL * FPS)):
        shutil.copy(out_dir / "cover.jpg", out_dir / f"{n + j:05d}.jpg")


def ffmpeg() -> str:
    return shutil.which("ffmpeg") or __import__("imageio_ffmpeg").get_ffmpeg_exe()


def encode(work: Path, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([ffmpeg(), "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(work / "frames" / "%05d.jpg"),
                    "-i", str(work / "sound.wav"), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "libx264", "-crf", "19",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", str(out)], check=True)
    shutil.copy(work / "frames" / "cover.jpg", out.with_suffix(".jpg"))


def rough_voices(it: dict, wps: float = 3.2) -> list[np.ndarray]:
    rng = np.random.default_rng(1)
    return [(rng.standard_normal(int(max(1, len(b["say"].split())) / wps * SR)) * 0.2).astype(np.float32) for b in it["beats"]]


def cover_time(it: dict, tl: dict) -> float:
    k = it.get("cover_beat", 0)
    return tl["beats"][k]["end"] - 0.05


def unsafe(items: list[dict]) -> dict[str, list[str]]:
    """Key elements outside the phone's safe area or overflowing, per video (stand-in voices)."""
    from playwright.sync_api import sync_playwright
    found = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H})
        for it in items:
            tl = timeline(it, rough_voices(it), track_for(it))
            page.goto(STAGE.as_uri())
            page.evaluate("document.fonts.ready")
            page.evaluate("tl => setup(tl)", tl)
            times = [b["end"] - 0.05 for b in tl["beats"]] + [c["t1"] - 0.05 for b in tl["beats"] for c in b["chunks"]]
            bad = set()
            for t in sorted(times):
                page.evaluate(f"render({t})")
                bad.update(f"{x} at {t:.1f}s" for x in page.evaluate("L => unsafe(L)", SAFE))
            found[it["id"]] = sorted(bad)
        browser.close()
    return found


def render(item_id: str, voice_dir: Path | None, out: Path) -> dict:
    it = get(item_id)
    track = track_for(it)
    if voice_dir:
        meta = json.loads((voice_dir / "meta.json").read_text())
        voices = [load(voice_dir / m["file"]) for m in meta]
    else:
        voices = rough_voices(it)
    tl = timeline(it, voices, track)
    work = Path(tempfile.mkdtemp(prefix="fin-"))
    (work / "frames").mkdir()
    frames(tl, work / "frames", cover_at=cover_time(it, tl))
    soundtrack(it, tl, voices, track, work / "sound.wav")
    encode(work, out)
    shutil.rmtree(work, ignore_errors=True)
    return {"video": str(out), "seconds": round(tl["total"] + COVER_TAIL, 2), "music": track}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("id")
    ap.add_argument("--rough", action="store_true", help="stand-in voice, for a layout preview")
    ap.add_argument("--no-check", action="store_true", help="skip the whisper check (local preview)")
    a = ap.parse_args()
    voice_dir = None
    if not a.rough:
        from fs.voice import voice
        voice_dir = OUT / "voice" / a.id
        voice(get(a.id), voice_dir, check=not a.no_check)
    print(json.dumps(render(a.id, voice_dir, OUT / f"{a.id}.mp4")))


if __name__ == "__main__":
    main()
