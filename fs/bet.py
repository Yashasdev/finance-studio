"""The Bet (format "bet", from Dec 2026): two friends, one goal, a silly forfeit for the loser, and real-life weeks that swap the lead.

    python -m fs.bet ledger               # print the week-by-week ledger
    python -m fs.bet stills [t ...]       # stills into out/bet/ (stand-in voice unless the real one exists)
    python -m fs.bet voice | render       # narrate; render out/bet/bet-01.mp4

The ledger below is the only place a dollar amount is typed. Every total on screen, in a caption or in the narration is
computed from it, and tests/test_bet.py re-adds it. The scene is B.bet in fs/stage.html. fs/items.load() adds episodes() to
items.json's list, so the build voices, renders and publishes them like every other video.
"""

from __future__ import annotations

import json
import sys
import zlib
from pathlib import Path

import numpy as np
import soundfile as sf

from bk import music, sound
from fs import make

OUT = make.OUT / "bet"
ID = "bet-01"
YOU, FRIEND = 0, 1

GOAL = 1000
PAY = [190, 260]          # example take-home pay a week
AUTO = 75                 # you: moves to savings every payday, before anything else
LEFT, ORDER = 100, 20     # friend: what's left at the end of a week with no delivery; the price of one delivery
ORDERS = [0, 0, 0, 1, 2, 2, 2, 2, 1, 2, 4]    # friend's deliveries, week 1 on
EXTRA = {4: [(YOU, "tire", -120)], 6: [(YOU, "refund", 300)], 8: [(FRIEND, "shift", 100), (FRIEND, "shift", 100)]}


def tally(periods: list[tuple[int, list[tuple]]]) -> list[dict]:
    """Any episode's ledger. periods: (habit count, [(who, what, amount) or (who, what, amount, {extra fields})]) per
    week/month/day. One entry each: every move with its side's total after it, both totals, the habit count so far."""
    tot, orders, weeks = [0, 0], 0, []
    for n, (k, ms) in enumerate(periods, 1):
        orders += k
        moves = []
        for who, what, amt, *more in ms:
            tot[who] += amt
            moves.append({"who": who, "what": what, "amt": amt, "after": tot[who], **(more[0] if more else {})})
        weeks.append({"week": n, "orders": k, "orders_total": orders, "moves": moves, "totals": list(tot)})
    return weeks


def ledger() -> list[dict]:
    """Episode 1, one entry a week: every move (who, what, amount, their total after it), both totals, deliveries so far."""
    return tally([(k, [(FRIEND, "left", LEFT - ORDER * k), (YOU, "auto", AUTO), *EXTRA.get(n, [])]) for n, k in enumerate(ORDERS, 1)])


CHECKED = {"by": "blind subagent", "date": "2026-12-23", "notes": "PASS: every total, lead change and the two-fewer-deliveries line recomputed."}   # only after a separate blind check


class Episode:
    """What the shared timeline and soundtrack need to know about one episode. regular: the moves that happen every
    period, with when they land after the period starts (lag(move, period) in seconds); every other move is an event,
    placed by its beat's `extra` fraction. hit / bell: event kinds that get the crash or the bell."""

    def __init__(self, id, ledger, item, regular, lag, hit=("tire",), bell=("refund",)):
        self.id, self.ledger, self.item, self.regular, self.lag, self.hit, self.bell = id, ledger, item, set(regular), lag, set(hit), set(bell)


def registry() -> dict[str, Episode]:
    from fs import bet_eps
    one = Episode(ID, ledger, lambda: item(), {"left", "auto"},
                  lambda m, w: 0.12 + (0.1 * w["orders"] if m["what"] == "left" else 0))
    return {e.id: e for e in [one, *bet_eps.EPISODES]}


def episodes() -> list[dict]:
    return [e.item() for e in registry().values()]


def leader(totals: list[int]) -> int | None:
    return None if totals[0] == totals[1] else int(totals[1] > totals[0])


def swaps(weeks: list[dict]) -> list[int]:
    who = [leader(w["totals"]) for w in weeks]
    return [w["week"] for w, a, b in zip(weeks[1:], who, who[1:]) if a != b]


ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def small(n: int) -> str:
    return ONES[n] if n < 20 else TENS[n // 10] + (f"-{ONES[n % 10]}" if n % 10 else "")


def say(n: int) -> str:
    """How people say it: 225 -> two twenty-five, 300 -> three hundred, 1005 -> one thousand and five."""
    if n >= 1000:
        return f"{small(n // 1000)} thousand" + (f" and {small(n % 1000)}" if n % 1000 else "")
    if n >= 100:
        return small(n // 100) + (f" {small(n % 100)}" if n % 100 else " hundred")
    return small(n)


def full(n: int) -> str:
    """190 -> a hundred ninety. For amounts that could be heard as cents (one ninety, nine eighty)."""
    return ("a" if n // 100 == 1 else small(n // 100)) + " hundred" + (f" {small(n % 100)}" if n % 100 else "")


def item() -> dict:
    L = {w["week"]: w for w in ledger()}
    T = {n: w["totals"] for n, w in L.items()}
    last = max(L)
    short = GOAL - T[last][FRIEND]
    before = last - 1
    need = GOAL - T[before][FRIEND]
    skip = need // ORDER                                  # fewer orders that would have won it a week earlier
    tire, refund = -EXTRA[4][0][2], EXTRA[6][0][2]
    shifts = sum(m[2] for m in EXTRA[8])
    d = lambda n: f"${n:,}"                               # noqa: E731
    wk = lambda n, **k: {"wk": n, **k}                    # noqa: E731
    beats = [
        {"say": "First to a thousand dollars wins. Loser posts the apology.",
         "cap": f"First to {d(GOAL)} wins. Loser posts the apology.", "nocap": True,
         "add": [{"hl": 0, "on": "first"}, {"hl": 1, "on": "loser"}]},
        {"say": f"You make {full(PAY[0])} a week, and {small(AUTO)} auto-saves every payday.",
         "cap": f"You make {d(PAY[0])} a week. *{d(AUTO)}* auto-saves *every payday.*",
         "add": [{"plan": YOU, "at": 0.0}]},
        {"say": f"Your friend makes {full(PAY[1])}, and saves whatever's left.",
         "cap": f"Your friend makes *{d(PAY[1])}.* Saves *whatever's left.*", "add": [{"plan": FRIEND, "at": 0.0}]},
        {"say": f"Week three: your friend's ahead, {say(T[3][1])} to {say(T[3][0])}.",
         "cap": f"Week 3: friend's ahead, *{d(T[3][1])}* to *{d(T[3][0])}.*",
         "add": [wk(1, at=0.0), wk(2, at=0.2), wk(3, at=0.4)]},
        {"say": f"Week four: flat tire. {full(tire).capitalize()} dollars, gone.",
         "cap": f"Week 4: *flat tire.* *{d(tire)},* gone.",
         "add": [wk(4, at=0.0, extra=0.62), {"banner": f"YOU: FLAT TIRE −{d(tire)}", "tone": "bad", "on": "flat", "for": 2.4}]},
        {"say": f"Week six: your tax refund lands. {say(refund).capitalize()} bucks, and you take the lead.",
         "cap": f"Week 6: your *tax refund.* *+{d(refund)},* and you *take the lead.*",
         "add": [wk(5, at=0.0), wk(6, at=0.17, extra=0.52),
                 {"banner": f"YOU: TAX REFUND +{d(refund)}", "tone": "good", "on": "refund", "for": 1.7},
                 {"banner": "YOU TAKE THE LEAD", "tone": "lead0", "on": "take", "for": 1.5}]},
        {"say": "Week eight: your friend works two extra shifts, and takes it right back.",
         "cap": "Week 8: friend works *2 extra shifts,* and *takes it right back.*",
         "add": [wk(7, at=0.0), wk(8, at=0.17, extra=0.52),
                 {"banner": f"FRIEND: {len(EXTRA[8])} EXTRA SHIFTS +{d(shifts)}", "tone": "good", "on": "extra", "for": 1.7},
                 {"banner": "FRIEND TAKES THE LEAD", "tone": "lead1", "on": "takes", "for": 1.5}]},
        {"say": f"But look at those bags. Delivery, {small(ORDER)} dollars at a time.",
         "cap": f"But look at *those bags.* Delivery, *{d(ORDER)}* at a time.",
         "add": [wk(9, at=0.0), {"bags": 1, "on": "bags", "for": 2.6},
                 {"banner": f"{L[9]['orders_total']} DELIVERIES × {d(ORDER)} = {d(L[9]['orders_total'] * ORDER)}", "tone": "bad",
                  "on": "delivery", "for": 2.2}]},
        {"say": f"Week {small(before)}: {say(T[before][1])} to {say(T[before][0])}. Your friend needs just {small(need)} bucks.",
         "cap": f"Week {before}: *{d(T[before][1])}* to *{d(T[before][0])}.* Friend needs *just {d(need)}.*",
         "add": [wk(before, at=0.0), {"tense": 1, "at": 0.3},
                 {"banner": f"FRIEND NEEDS {d(need)}. YOU NEED {d(GOAL - T[before][0])}.", "tone": "plain", "on": "needs", "for": 2.6}]},
        {"say": f"Week {small(last)}: {small(ORDERS[-1])} deliveries. Only {small(L[last]['moves'][0]['amt'])} dollars left. {full(T[last][1]).capitalize()}.",
         "cap": f"Week {last}: *{ORDERS[-1]} deliveries.* Only *{d(L[last]['moves'][0]['amt'])}* left. *{d(T[last][1])}.*",
         "add": [wk(last, at=0.0, only=FRIEND, late=0.62),
                 {"banner": f"FRIEND: {d(short)} SHORT", "tone": "bad", "on": d(T[last][1]), "for": 1.6}]},
        {"say": f"Your {small(AUTO)} moved on payday. {say(T[last][0]).capitalize()}. You win.",
         "cap": f"Your *{d(AUTO)}* moved *on payday.* *{d(T[last][0])}.* You win!",
         "add": [wk(last, at=0.12, only=YOU, climb=1.5), {"win": YOU, "on": "win"},
                 {"banner": f"YOU WIN, {d(T[last][0])} TO {d(T[last][1])}", "tone": "lead0", "on": "win", "for": 2.6}]},
        {"say": f"{small(skip).capitalize()} fewer deliveries by week {small(before)}, and your friend wins.",
         "cap": f"*{skip} fewer deliveries* by week {before}, and *your friend wins.*",
         "add": [{"post": 1, "at": 0.0, "lines": ["I'm sorry.", "I said I'd win.", f"I was {d(short)} short."]},
                 {"skip": [L[before]["orders_total"] - j for j in range(skip)], "on": "fewer"},
                 {"banner": f"{skip} FEWER BAGS = FRIEND WINS", "tone": "lead1", "on": "fewer", "for": 9}]},
        {"say": "You saved first. Your friend saved last.",
         "cap": "You *saved first.* Your friend *saved last.*",
         "add": [{"why": ["SAVED FIRST", "SAVED LAST"], "gap": 1.0, "at": 0.0}]},
        {"say": "Send this to the friend who thinks they'd win.", "nocap": True, "add": [{"end": 1, "at": 0.0}]},
    ]
    for b in beats:
        b["scene"] = "a"
    deliveries = L[last]["orders_total"]
    return {"id": ID, "format": "bet", "series": "", "for": "", "cover_beat": 0,
            "title": f"First to {d(GOAL)} wins", "hook": f"You vs your best friend. First to {d(GOAL)} wins. Loser posts the apology.",
            "send": "Send this to the friend who thinks they'd win.", "ask": "What does the loser have to post? 👇",
            "caption": [f"You make {d(PAY[0])} a week and auto-save {d(AUTO)} every payday. Your friend makes {d(PAY[1])} and saves whatever's left.",
                        f"{deliveries} deliveries at {d(ORDER)} each cost your friend {d(deliveries * ORDER)}. {skip} fewer by week {before} would have won it.",
                        "", "Made-up friends, example numbers. Not advice."],
            "checks": [f"{deliveries} * {ORDER} == {deliveries * ORDER}", f"{T[before][FRIEND]} + {skip} * {ORDER} == {T[before][FRIEND] + skip * ORDER}",
                       f"{T[before][FRIEND] + skip * ORDER} >= {GOAL}", f"{T[last][YOU]} >= {GOAL}", f"{GOAL} - {T[last][FRIEND]} == {short}"],
            "facts": [], **({"checked": CHECKED} if CHECKED else {}),
            "speed": 1.12, "music_styles": ["pop", "house"], "scenes": {"a": {
        "type": "bet", "goal": GOAL, "names": ["You", "Best friend"], "pay": PAY, "auto": AUTO, "order": ORDER,
        "end": ["Send this to", "the friend who", "thinks they'd win."]}}, "beats": beats}


def timeline(it: dict, voices: list[np.ndarray], track: str) -> dict:
    """make.timeline, then every week element is filled from the ledger with absolute times for each move."""
    ep = registry()[it["id"]]
    L = {w["week"]: w for w in ep.ledger()}
    gap, tail, make.GAP, make.TAIL = make.GAP, make.TAIL, 0.12, 1.0   # shorter breaths than the studio's cards
    try:
        tl = make.cards_timeline(it, voices, track)
    finally:
        make.GAP, make.TAIL = gap, tail
    s = tl["scenes"][0]
    s["start"] = -1.0            # frame one is complete: no fade-in
    for b, src in zip(tl["beats"], it["beats"]):
        if src.get("nocap"):
            b["chunks"] = []
    spans = {round(b["start"], 3): b for b in tl["beats"]}
    moves, weeks = [], []
    for e in s["els"]:
        if "wk" not in e:
            continue
        w, t = L[e["wk"]], e["t"]
        beat = max((b for b in tl["beats"] if b["start"] <= t + 0.01), key=lambda b: b["start"])
        span = beat["end"] - beat["start"]
        if e.get("only") != YOU:
            weeks.append({"t": t, "week": e["wk"]})
        seen: dict[str, int] = {}
        for m in w["moves"]:
            if "only" in e and m["who"] != e["only"]:
                continue
            if m["what"] in ep.regular:
                at = t + (span * e["late"] if "late" in e else ep.lag(m, w))
            else:                                      # repeats of one event in a period (two shifts) land 0.4 s apart
                at = beat["start"] + span * e["extra"] + 0.4 * seen.get(m["what"], 0)
                seen[m["what"]] = seen.get(m["what"], 0) + 1
            moves.append({**m, "week": e["wk"], "t": round(at, 3), "dur": e.get("climb", 0.35)})
        if e.get("only") != YOU:
            base = w["orders_total"] - w["orders"]
            gap = 0.22 if w["orders"] > 2 else 0.12
            s.setdefault("bags", []).extend({"t": round(t + 0.05 + gap * j, 3), "n": base + j + 1} for j in range(w["orders"]))
    moves.sort(key=lambda m: m["t"])
    for e in s["els"]:                               # a banner never outlives its week: its numbers would be wrong
        later = [w["t"] for w in weeks if w["t"] > e["t"]]
        if "banner" in e and later:
            e["for"] = round(min(e["for"], min(later) - e["t"]), 3)
    # each side's moves must play in ledger order, or a total on screen would be wrong
    for who in (YOU, FRIEND):
        run = 0
        for m in (m for m in moves if m["who"] == who):
            run += m["amt"]
            assert run == m["after"], (m, run)
    s["cfg"] = {**s["cfg"], "moves": moves, "weeks": weeks, "bags": s.pop("bags", []), "beats": sorted(spans)}
    return tl


def soundtrack(it: dict, tl: dict, voices: list[np.ndarray], track: str, path: Path) -> None:
    """The studio's mix (voice, ducked original bed) with hits on this scene's own events."""
    total, SR = tl["total"] + make.COVER_TAIL, make.SR
    n = int(total * SR) + SR
    buf, voiced = np.zeros(n, np.float32), np.zeros(n, bool)
    rng = np.random.default_rng(zlib.crc32(it["id"].encode()))

    def add(x, at, gain):
        x = x if x.ndim == 1 else x.mean(axis=1)
        i = int(max(0, at) * SR)
        k = min(len(x), n - i)
        if k > 0:
            buf[i:i + k] += x[:k].astype(np.float32) * gain

    for b, v in zip(tl["beats"], voices):
        add(v / (np.abs(v).max() or 1) * 0.9, b["start"], 1.0)
        voiced[int(b["start"] * SR): int(b["start"] * SR) + len(v)] = True
    c, els = tl["scenes"][0]["cfg"], tl["scenes"][0]["els"]
    ep = registry()[it["id"]]
    for m in c["moves"]:
        if m["what"] in ep.hit:
            add(sound.whoosh(rng, 0.5), m["t"] - 0.5, 0.16)
            add(sound.impact(rng), m["t"], 0.34)
        elif m["what"] in ep.bell:
            add(sound.whoosh(rng, 0.4), m["t"] - 0.45, 0.12)
            add(sound.bell(), m["t"], 0.2)
        elif m["dur"] > 1:
            add(sound.riser(rng, m["dur"]), m["t"], 0.10)
        else:
            add(sound.pop(1.25 if m["who"] == YOU else 1.0), m["t"], 0.13)
    for b in c["bags"]:
        add(sound.pop(0.75), b["t"] + 0.3, 0.10)
    for e in els:
        if "win" in e:
            add(sound.bell(), e["t"], 0.24)
            add(sound.crowd(rng, 2.2), e["t"], 0.10)
        elif "post" in e or "end" in e:
            add(sound.whoosh(rng, 0.35), e["t"] - 0.05, 0.12)
        elif "plan" in e:
            add(sound.pop(1.1), e["t"], 0.14)
    bed = music.render(track, total)[:n].mean(axis=1)
    duck = np.convolve(np.where(voiced[: len(bed)], 0.32, 1.0), np.ones(4410) / 4410, mode="same")
    buf[: len(bed)] += (bed * duck * 0.16).astype(np.float32)
    buf = buf[: int(total * SR)]
    sf.write(path, buf / (np.abs(buf).max() or 1) * 0.9, SR)


def vdir(it: dict) -> Path:
    return OUT / "voice" if it["id"] == ID else OUT / it["id"] / "voice"


def load_all(it: dict) -> tuple[list[np.ndarray], bool]:
    meta = vdir(it) / "meta.json"
    if meta.exists():
        m = json.loads(meta.read_text())
        if [x.get("say") for x in m] == [b["say"] for b in it["beats"]]:
            return [make.load(vdir(it) / x["file"]) for x in m], True
    return make.rough_voices(it), False


def stills(tl: dict, times: list[float], prefix: str = "s") -> list[str]:
    from playwright.sync_api import sync_playwright
    OUT.mkdir(parents=True, exist_ok=True)
    bad = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": make.W, "height": make.H})
        pg.goto(make.STAGE.as_uri())
        pg.evaluate("document.fonts.ready")
        pg.evaluate("tl => setup(tl)", tl)
        for t in times:
            pg.evaluate(f"render({t})")
            pg.screenshot(path=str(OUT / f"{prefix}-{t:05.1f}.jpg"), type="jpeg", quality=80)
            bad += [f"{t:.1f}: {x}" for x in pg.evaluate("L => unsafe(L)", make.SAFE)]
        b.close()
    return bad


def main() -> None:
    """python -m fs.bet <cmd> [bet-NN] [times...]; the episode defaults to bet-01."""
    cmd, args = sys.argv[1], sys.argv[2:]
    eid = args.pop(0) if args and args[0].startswith("bet-") else ID
    ep = registry()[eid]
    it = ep.item()
    pre = "" if eid == ID else eid + "-"
    if cmd == "ledger":
        for w in ep.ledger():
            print(w["week"], w["totals"], f"habit {w['orders_total']}", [(m["who"], m["what"], m["amt"]) for m in w["moves"]])
        print("lead swaps in", swaps(ep.ledger()))
        return
    if cmd == "script":
        print("\n".join(b["say"] for b in it["beats"]))
        return
    if cmd == "voice":
        from fs.voice import voice
        meta = voice(it, vdir(it))
        (vdir(it) / "meta.json").write_text(json.dumps([{**m, "say": b["say"]} for m, b in zip(meta, it["beats"])], indent=1))
        return
    voices, real = load_all(it)
    track = make.track_for(it)
    tl = timeline(it, voices, track)
    print("real voice" if real else "stand-in voice", tl["total"], track, [b["start"] for b in tl["beats"]])
    if cmd == "stills":
        print(stills(tl, [float(x) for x in args] or [b["end"] - 0.05 for b in tl["beats"]], pre + "s"))
        return
    if cmd == "safe":
        print(stills(tl, [k / 4 for k in range(int(tl["total"] * 4))], pre + "safe") or "safe area clean")
        return
    print(make.render(eid, vdir(it) if real else None, OUT / f"{eid}.mp4"))


if __name__ == "__main__":
    main()
