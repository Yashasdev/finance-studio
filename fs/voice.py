"""The narrator: Kokoro (open-weight, Apache 2.0) voice af_heart, run on the CPU through kokoro-onnx.

    python -m fs.voice scam-01 OUT_DIR

Every line is transcribed with faster-whisper and compared with the script; a line that doesn't match is spoken
again at a slightly different speed, up to four times, or the build stops for that video. Writes line00.wav ...
and meta.json (each line's file, length and what was heard).
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
from difflib import SequenceMatcher
from pathlib import Path

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parent.parent
KOKORO = Path(os.environ.get("KOKORO_DIR", Path.home() / ".cache" / "kokoro"))
MODEL_URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
VOICE, SPEED = "af_heart", 1.12   # about 190-200 words a minute: calm, clear, a little quicker than conversation
SPEEDS = [SPEED, 1.06, 1.16, 1.02]
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def model() -> tuple[Path, Path]:
    KOKORO.mkdir(parents=True, exist_ok=True)
    paths = KOKORO / "kokoro-v1.0.onnx", KOKORO / "voices-v1.0.bin"
    for p in paths:
        if not p.exists():
            urllib.request.urlretrieve(MODEL_URL + p.name, p.with_suffix(".part"))
            p.with_suffix(".part").rename(p)
    return paths


def spoken(text: str) -> str:
    """What the narrator says for a written line: $1,126.83 -> 1,126 dollars and 83 cents, 24% -> 24 percent,
    401(k) -> four oh one K. Write years and anything unusual out in words in the script itself."""
    def cents(m):
        whole, cent = m.group(1), m.group(2)
        out = f"{whole} dollar{'' if whole == '1' else 's'}"
        return out + (f" and {int(cent)} cents" if int(cent) else "")
    text = text.replace("401(k)", "four oh one K").replace("401k", "four oh one K")
    text = re.sub(r"\$([\d,]+)\.(\d\d)\b", cents, text)
    text = re.sub(r"\$([\d,.]+) (million|billion|thousand)", r"\1 \2 dollars", text)
    text = re.sub(r"\$([\d,]+)(?=[- ](?:a|an|per|each|every|bill|car|phone|game|fee|coffee|meal|shirt|ticket|deposit|refund|payment|limit|balance)\b)",
                  lambda m: f"{m.group(1)} dollar", text)
    text = re.sub(r"\$([\d,]+)", lambda m: f"{m.group(1)} dollar{'' if m.group(1) == '1' else 's'}", text)
    text = re.sub(r"(\d)%", r"\1 percent", text)
    text = text.replace("APR", "A P R").replace("APY", "A P Y").replace("FDIC", "F D I C").replace("IRS", "I R S")
    text = text.replace("−", "minus ").replace("*", "")
    return text


def words(text: str) -> list[str]:
    """Words to compare, without numbers (the transcriber writes 24 or twenty-four either way)."""
    out = re.sub(r"[^a-z0-9 ]", " ", text.lower().replace("-", " ").replace("'", "")).split()
    nums = set(ONES) | set(TENS) | {"hundred", "thousand", "million", "billion", "point", "and", "dollars", "dollar",
                                    "cents", "percent", "a", "the"}
    return [w for w in out if w not in nums and not re.fullmatch(r"\d+(st|nd|rd|th|s|k)?", w)]


def heard_ok(say: str, heard: str) -> tuple[bool, str]:
    want, got = "".join(words(say)), "".join(words(heard))
    if not want:
        return True, ""
    whole = SequenceMatcher(None, want, got).ratio()
    end = SequenceMatcher(None, want[-8:], got[-8:]).ratio()
    ok = whole >= 0.82 and end >= 0.6
    return ok, "" if ok else f"match {whole:.2f}, end {end:.2f}"


def trim(x: np.ndarray, floor: float = 0.01) -> np.ndarray:
    loud = np.flatnonzero(np.abs(x) > floor)
    return x[max(loud[0] - 400, 0): loud[-1] + 2400] if len(loud) else x


def voice(item: dict, out: Path, check: bool = True) -> list[dict]:
    from kokoro_onnx import Kokoro
    k = Kokoro(*map(str, model()))
    whisper = None
    if check:
        try:
            from faster_whisper import WhisperModel
            whisper = WhisperModel("small.en", device="cpu", compute_type="int8")
        except ImportError:
            if os.environ.get("CI"):
                raise
            print("faster-whisper isn't installed: lines are not transcribed (local preview only)", file=sys.stderr)
    out.mkdir(parents=True, exist_ok=True)
    meta = []
    for i, beat in enumerate(item["beats"]):
        text = spoken(beat["say"])
        for attempt, speed in enumerate(SPEEDS):
            samples, sr = k.create(text, voice=item.get("voice", VOICE), speed=speed * item.get("speed", 1.0), lang="en-us")
            x = trim(np.asarray(samples, np.float32))
            path = out / f"line{i:02d}.wav"
            sf.write(path, x, sr)
            if not whisper:
                heard, ok, why = "", True, ""
                break
            segs, _ = whisper.transcribe(str(path), language="en", beam_size=5)
            heard = " ".join(s.text.strip() for s in segs)
            ok, why = heard_ok(beat["say"], heard)
            if ok:
                break
            print(f"{item['id']} line {i} try {attempt + 1}: heard {heard!r} ({why})", file=sys.stderr)
        if not ok:
            raise RuntimeError(f"{item['id']} line {i} never came out right: {beat['say']!r}, heard {heard!r}")
        meta.append({"file": path.name, "seconds": round(len(x) / sr, 3), "heard": heard})
        print(f"{item['id']} line {i}: {meta[-1]['seconds']}s", flush=True)
    (out / "meta.json").write_text(json.dumps(meta, indent=1))
    return meta


if __name__ == "__main__":
    from fs.items import get
    voice(get(sys.argv[1]), Path(sys.argv[2]))
