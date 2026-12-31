"""Build every checked item in items.json that isn't published yet (or whose script changed), and publish it.

    python -m fs.build [--max 8] [--dry] [--only id1,id2]

Published videos live on this repo's GitHub release "videos" (public URLs, no keys): <id>.mp4, <id>.jpg (cover) and
<id>.json (what the poster needs), plus index.json listing everything published, in items.json order. Finance
Explained's poster in Yashasdev/act-reels reads index.json and posts the next video of a slot's format that it hasn't
posted yet. Only items with "checked" (a separate blind fact check agreed) are built.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

from fs import items as I

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out"
RELEASE = "videos"
REPO = "Yashasdev/finance-studio"
BUILD = 2  # raise to rebuild every published video
CAPTION_ONLY = ("send", "ask", "caption", "hook", "title", "checked", "facts", "season", "opener")


def item_hash(it: dict) -> str:
    core = {k: v for k, v in it.items() if k not in CAPTION_ONLY}
    return hashlib.sha1(json.dumps([BUILD, core], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12]


def gh(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["gh", *args], capture_output=True, text=True, check=check)


def published_index(tries: int = 4, wait: float = 30) -> dict[str, dict]:
    """The published index. Only a missing release means "nothing published": any other failure (a GitHub 5xx)
    retries, then stops the build. Treating an outage as an empty index once rebuilt the first 8 items and
    overwrote index.json with just those 8 (Dec 10, 2026)."""
    err = ""
    for k in range(tries):
        r = gh("release", "download", RELEASE, "-R", REPO, "-p", "index.json", "-O", "-", check=False)
        if not r.returncode:
            return {v["id"]: v for v in json.loads(r.stdout or "[]")}
        err = (r.stderr or "").strip()
        if "release not found" in err.lower():
            gh("release", "create", RELEASE, "-R", REPO, "--title", "Published Finance Explained videos",
               "--notes", "Rendered by the build workflow. index.json lists them in posting order.")
            return {}
        if k + 1 < tries:
            time.sleep(wait * (k + 1))
    raise SystemExit(f"could not read the published index.json ({err}); not building, so the index isn't overwritten")


def post_info(it: dict, result: dict) -> dict:
    """What the poster (act-reels reels/breakdown.py) reads: the caption fields, the length and the music."""
    why = "\n".join(it.get("caption", []))
    return {"id": it["id"], "format": it["format"], "title": it["title"], "sport": "money",
            "hook": it.get("hook", ""), "ask": it.get("ask", ""), "send": it["send"], "why": why,
            "series": it.get("series", ""), "for": it.get("for", ""),
            "seconds": result["seconds"], "music": result["music"], "hash": item_hash(it),
            "sources": [f["source"] for f in it.get("facts", [])]}


def today() -> str:
    return datetime.now(timezone.utc).date().isoformat()


def in_season(it: dict, day: str) -> bool:
    """An item with "season": {"name": ..., "until": "YYYY-MM-DD"} is only listed through that day."""
    return not it.get("season") or day <= it["season"]["until"]


def listing_order(items: list[dict], day: str) -> list[dict]:
    """Posting order: a hit's sequels ("priority": true) first, then in-season items (they only make sense this
    week), then everything else in items.json order. Items past their season are left out, so they never post."""
    live = [i for i in items if in_season(i, day)]
    pri = [i for i in live if i.get("priority")]
    sea = [i for i in live if i.get("season") and not i.get("priority")]
    return pri + sea + [i for i in live if not i.get("priority") and not i.get("season")]


def publish_index(items: list[dict], index: dict[str, dict]) -> None:
    # the poster (oldest unposted of a format) takes the first unposted entry of a format in this order
    listing = [index[i["id"]] for i in listing_order(items, today()) if i["id"] in index]
    OUT.mkdir(exist_ok=True)
    (OUT / "index.json").write_text(json.dumps(listing, indent=1, ensure_ascii=False))
    gh("release", "upload", RELEASE, "-R", REPO, "--clobber", str(OUT / "index.json"))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=8)
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    items = I.load()
    only = {x for x in a.only.split(",") if x}
    want = [i for i in items if I.publishable(i) and in_season(i, today()) and (not only or i["id"] in only)]
    for i in items:
        if i.get("checked") and I.problems(i):
            print(f"::error::{i['id']} has problems: {I.problems(i)}")
    index = {} if a.dry else published_index()
    # caption-only changes: update the index entry without rebuilding the video
    refreshed = False
    for it in want:
        v = index.get(it["id"])
        if v and v.get("hash") == item_hash(it):
            new = {**v, **{k: x for k, x in post_info(it, {"seconds": v["seconds"], "music": v["music"]}).items()}}
            if new != v:
                index[it["id"]] = new
                refreshed = True
    build = [i for i in want if index.get(i["id"], {}).get("hash") != item_hash(i)][: a.max]
    print(f"{len(items)} items, {len(want)} checked, {len(index)} published, building {[i['id'] for i in build]}")
    if not build:
        # republish when captions changed or the order did (a season started or ended)
        if refreshed or [i["id"] for i in listing_order(items, today()) if i["id"] in index] != list(index):
            publish_index(items, index)
        return
    from fs import make, voice
    OUT.mkdir(exist_ok=True)
    built = []
    for it in build:
        print(f"== {it['id']} {it['title']}", flush=True)
        vdir = Path(tempfile.mkdtemp()) / it["id"]
        try:
            voice.voice(it, vdir)
        except RuntimeError as e:
            print(f"::error::{e}; skipping {it['id']}")
            continue
        result = make.render(it["id"], vdir, OUT / f"{it['id']}.mp4")
        if result["seconds"] > 59:
            print(f"::error::{it['id']} is {result['seconds']} s; Shorts must be under 60. Shorten it.")
            continue
        info = post_info(it, result)
        (OUT / f"{it['id']}.json").write_text(json.dumps(info, indent=1, ensure_ascii=False))
        print(f"   rendered {result['seconds']} s with {result['music']}", flush=True)
        built.append(it["id"])
        if not a.dry:
            gh("release", "upload", RELEASE, "-R", REPO, "--clobber",
               *(str(OUT / f"{it['id']}{ext}") for ext in (".mp4", ".jpg", ".json")))
            index[it["id"]] = info
            publish_index(items, index)
    print(f"built {built}")
    if not built:
        raise SystemExit("no video could be built")


if __name__ == "__main__":
    main()
