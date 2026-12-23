"""items.json: every video, in posting order per format. Append only; never reorder or renumber a published id.

Each item:
  id          "<format>-NN" (format: scam, sendto, cheat, worth, paths, ...)
  format      which posting slot picks it (the act-reels subject's "format")
  series      the label under the wordmark ("SPOT THE SCAM #1")
  for         the audience banner, on screen from the first frame ("anyone with a phone")
  title, hook the caption's title and first question; send: the caption's first line (names a person)
  ask         the comment question in the caption; caption: extra caption lines (the written summary)
  scenes      {id: {type, ...}} drawn by fs/stage.html (title, phone, sheet, receipt, big, bars, steps, compare, send, story, split)
  beats       [{say, cap?, scene, add: [elements]}]: one spoken line each; cap is the on-screen text (*accent*)
  checks      Python expressions that must all be True: every number said or shown is computed here
  facts       the real-world claims, each with a source; a separate blind check confirms them before publishing
  checked     {"by": "...", "date": "YYYY-MM-DD", "notes": "..."}: set only after the blind check agrees
"""

from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ITEMS = ROOT / "items.json"
SCENES = {"title", "phone", "sheet", "receipt", "big", "bars", "steps", "compare", "send", "story", "split", "race", "bet"}
BANNED = ["guaranteed", "risk-free", "risk free", "you will have", "get rich", "financial advice"]


def load() -> list[dict]:
    """items.json, then The Bet's episodes, whose scripts are computed from their ledger (fs/bet.py)."""
    from fs import bet
    return json.loads(ITEMS.read_text()) + bet.episodes()


def get(item_id: str) -> dict:
    return next(i for i in load() if i["id"] == item_id)


def fv(rate: float, years: float, pmt: float = 0, pv: float = 0, per: int = 1) -> float:
    """Future value: pv now plus pmt at the end of every period, at `rate` a year compounded `per` times a year."""
    r, n = rate / per, years * per
    return pv * (1 + r) ** n + (pmt * (((1 + r) ** n - 1) / r) if r else pmt * n)


def payment(principal: float, rate: float, months: int) -> float:
    r = rate / 12
    return principal * r / (1 - (1 + r) ** -months)


def card_months(balance: float, apr: float, pay: float) -> tuple[int, float]:
    """Months to pay off a card balance at a fixed monthly payment, and the total interest (monthly APR/12)."""
    m, interest = 0, 0.0
    while balance > 0.005:
        i = round(balance * apr / 12, 2)
        interest += i
        balance = balance + i - pay
        m += 1
        if m > 1200:
            raise ValueError("never paid off")
    return m, round(interest, 2)


ENV = {"math": math, "fv": fv, "payment": payment, "card_months": card_months, "round": round, "abs": abs}


def problems(it: dict) -> list[str]:
    out = []
    for k in ("id", "format", "series", "for", "title", "send", "scenes", "beats", "checks", "facts"):
        if k not in it:
            out.append(f"missing {k}")
    if out:
        return out
    for sid, s in it["scenes"].items():
        if s.get("type") not in SCENES:
            out.append(f"scene {sid}: unknown type {s.get('type')}")
    for k, b in enumerate(it["beats"]):
        if b["scene"] not in it["scenes"]:
            out.append(f"beat {k}: no scene {b['scene']}")
        text = (b["say"] + " " + b.get("cap", "")).lower()
        for w in BANNED:
            if w in text:
                out.append(f"beat {k}: says {w!r}")
    if not it["send"].lower().startswith("send this to"):
        out.append("send line must start with 'Send this to'")
    for c in it["checks"]:
        try:
            if eval(c, {"__builtins__": {}}, ENV) is not True:
                out.append(f"check failed: {c}")
        except Exception as e:  # noqa: BLE001
            out.append(f"check error: {c}: {e}")
    return out


def publishable(it: dict) -> bool:
    return not it.get("placeholder") and bool(it.get("checked")) and not problems(it)


if __name__ == "__main__":
    bad = {i["id"]: p for i in load() if (p := problems(i))}
    print(json.dumps(bad, indent=1) if bad else "all items pass")
    raise SystemExit(1 if bad else 0)
