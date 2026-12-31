"""Compare tagged items with the rest of their format at the 1-day snapshot, from act-reels data.

An experiment tags items in items.json (for example "opener": "situation"). This joins act-reels history (which video
posted in which slot) and metrics (its numbers) back to items.json by id, and prints, per platform, the median day-1
views and the shares and saves per reach for the tagged posts against the untagged ones of the same format.

    python -m fs.experiment opener situation --format split --since 2027-01-01
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from statistics import median

from fs import items as I

BRAND = Path("/Users/yashasdev/act-reels-finance/brands/money")


def rows(history: list[dict], metrics: dict, items: list[dict], key: str, value, fmt: str, since: str = "") -> list[dict]:
    """One row per post with a day-1 snapshot: {"group": "tagged"|"rest", "platform", "views", "reach", "shares", "saves"}."""
    by_id = {i["id"]: i for i in items}
    posted = {}
    for e in history:
        fp = e.get("fingerprint", "")
        if e.get("subject") == fmt and fp.startswith("breakdown:id=") and e.get("date", "") >= since:
            posted[(e["date"], e["slot"])] = by_id.get(fp.split("=", 1)[1], {})
    out = []
    for p in metrics.get("posts", {}).values():
        it = posted.get((p.get("date"), p.get("slot")))
        snap = (p.get("snapshots") or {}).get("1d")
        if it is None or not snap:
            continue
        out.append({"group": "tagged" if it.get(key) == value else "rest", "platform": p["platform"],
                    **{k: snap.get(k) or 0 for k in ("views", "reach", "shares", "saves")}})
    return out


def summary(rs: list[dict]) -> dict:
    """{(group, platform): {"n", "views" (median), "shares_per_reach", "saves_per_reach"}}; rates pool all reach."""
    out = {}
    for g in ("tagged", "rest"):
        for plat in sorted({r["platform"] for r in rs}):
            sel = [r for r in rs if r["group"] == g and r["platform"] == plat]
            if not sel:
                continue
            reach = sum(r["reach"] for r in sel)
            out[(g, plat)] = {"n": len(sel), "views": median(r["views"] for r in sel),
                              "shares_per_reach": sum(r["shares"] for r in sel) / reach if reach else None,
                              "saves_per_reach": sum(r["saves"] for r in sel) / reach if reach else None}
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("key")
    ap.add_argument("value")
    ap.add_argument("--format", default="split")
    ap.add_argument("--since", default="")
    ap.add_argument("--brand", default=str(BRAND))
    a = ap.parse_args()
    b = Path(a.brand)
    rs = rows(json.loads((b / "history.json").read_text()), json.loads((b / "metrics.json").read_text()), I.load(),
              a.key, a.value, a.format, a.since)
    for (g, plat), s in summary(rs).items():
        pct = lambda x: "n/a" if x is None else f"{x:.2%}"  # noqa: E731
        print(f"{g:6} {plat:9} n={s['n']:<3} median views {s['views']:<7g} shares/reach {pct(s['shares_per_reach'])}"
              f"  saves/reach {pct(s['saves_per_reach'])}")


if __name__ == "__main__":
    main()
