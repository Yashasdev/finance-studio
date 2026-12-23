"""The Bet's episodes after the first (episode 1 and the shared engine are in fs/bet.py).

Each episode is a ledger (the only place its dollar amounts are typed) and a script computed from it. tests/test_bet.py
re-adds every ledger by hand and checks each episode's rules: nobody reaches the goal early, the lead swaps at least
twice, and the one-habit counterfactual in the last lines is true.
"""

from __future__ import annotations

from fs import bet
from fs.bet import FRIEND, YOU, full, small, say

d = lambda n: f"${n:,}"                               # noqa: E731
wk = lambda n, **k: {"wk": n, **k}                    # noqa: E731


# ---- bet-02: the $20-a-day week ----------------------------------------------------------------------------------
class Week20:
    ID = "bet-02"
    GOAL = 50
    DAY = 20                  # each friend gets $20 a day; what they don't spend is saved
    SPEND = [8, 5]            # example spending a day: you; your friend, before boba
    BOBA = 7
    BOBAS = [0, 1, 1, 1, 1, 2, 2]                     # your friend's bobas, day 1 on
    EXTRA = {4: [(YOU, "pizza", -25, {"prop": "bill", "label": "PIZZA NIGHT"})]}
    CHECKED = {"by": "blind subagent", "date": "2026-12-23", "notes": "FIX then PASS: every day's totals, lead changes and the one-fewer-boba line recomputed; wording fixed (almost every day, $7 for each boba, day 6/7 subjects)."}

    @classmethod
    def ledger(cls) -> list[dict]:
        return bet.tally([(k, [(FRIEND, "left", cls.DAY - cls.SPEND[FRIEND] - cls.BOBA * k), (YOU, "save", cls.DAY - cls.SPEND[YOU]),
                               *cls.EXTRA.get(n, [])]) for n, k in enumerate(cls.BOBAS, 1)])

    @classmethod
    def item(cls) -> dict:
        L = {w["week"]: w for w in cls.ledger()}
        T = {n: w["totals"] for n, w in L.items()}
        last = max(L)
        before = last - 1
        short, need = cls.GOAL - T[last][FRIEND], cls.GOAL - T[before][FRIEND]
        skip = -(-need // cls.BOBA)                       # fewer bobas by the day before that would have won it
        save, left1 = cls.DAY - cls.SPEND[YOU], L[1]["moves"][0]["amt"]
        pizza = -cls.EXTRA[4][0][2]
        cups = lambda n: L[n]["orders_total"]             # noqa: E731
        total = cups(last)
        beats = [
            {"say": f"{small(cls.DAY).capitalize()} bucks a day for a week. First to save {small(cls.GOAL)} wins. Loser posts the apology.",
             "cap": f"{d(cls.DAY)} a day for a week. First to save {d(cls.GOAL)} wins. Loser posts the apology.", "nocap": True,
             "add": [{"hl": 0, "on": "first"}, {"hl": 1, "on": "loser"}]},
            {"say": f"You spend {small(cls.SPEND[YOU])} a day, and save the rest.",
             "cap": f"You spend *{d(cls.SPEND[YOU])} a day.* Save *the rest.*", "add": [{"plan": YOU, "at": 0.0}]},
            {"say": f"Your friend spends just {small(cls.SPEND[FRIEND])}, plus {small(cls.BOBA)} dollars for each boba.",
             "cap": f"Your friend spends *just {d(cls.SPEND[FRIEND])},* plus *{d(cls.BOBA)} for each boba.*", "add": [{"plan": FRIEND, "at": 0.0}]},
            {"say": f"Day one: no boba. Your friend's ahead, {small(T[1][1])} to {small(T[1][0])}.",
             "cap": f"Day 1: *no boba.* Friend's ahead, *{d(T[1][1])}* to *{d(T[1][0])}.*", "add": [wk(1, at=0.0)]},
            {"say": f"Days two and three: boba both days. You lead, {small(T[3][0])} to {small(T[3][1])}.",
             "cap": f"Days 2 and 3: *boba both days.* You lead, *{d(T[3][0])}* to *{d(T[3][1])}.*",
             "add": [wk(2, at=0.0), wk(3, at=0.3)]},
            {"say": f"Day four: you pay for pizza night. {small(pizza).capitalize()} bucks, gone.",
             "cap": f"Day 4: you pay for *pizza night.* *{d(pizza)},* gone.",
             "add": [wk(4, at=0.0, extra=0.55), {"banner": f"YOU: PIZZA NIGHT −{d(pizza)}", "tone": "bad", "on": "pizza", "for": 1.6},
                     {"banner": "FRIEND TAKES THE LEAD", "tone": "lead1", "on": "gone", "for": 1.6}]},
            {"say": f"But look at those cups. Boba, {small(cls.BOBA)} dollars at a time.",
             "cap": f"But look at *those cups.* Boba, *{d(cls.BOBA)}* at a time.",
             "add": [wk(5, at=0.0), {"bags": 1, "on": "cups", "for": 2.6},
                     {"banner": f"{cups(5)} BOBAS × {d(cls.BOBA)} = {d(cups(5) * cls.BOBA)}", "tone": "bad", "on": "boba", "for": 2.2}]},
            {"say": f"Day six: two bobas. Your friend leads, {small(T[before][1])} to {small(T[before][0])}. Just {small(need)} bucks to go.",
             "cap": f"Day {before}: *two bobas.* Friend leads, *{d(T[before][1])}* to *{d(T[before][0])}.* *Just {d(need)} to go.*",
             "add": [wk(before, at=0.0), {"tense": 1, "at": 0.45},
                     {"banner": f"FRIEND NEEDS {d(need)}. YOU NEED {d(cls.GOAL - T[before][0])}.", "tone": "plain", "on": "just", "for": 2.6}]},
            {"say": f"Day seven: two more bobas. Your friend saves just {small(L[last]['moves'][0]['amt'])} dollar. {small(T[last][1]).capitalize()}.",
             "cap": f"Day {last}: *two more bobas.* Friend saves *just {d(L[last]['moves'][0]['amt'])}.* *{d(T[last][1])}.*",
             "add": [wk(last, at=0.0, only=FRIEND, late=0.6),
                     {"banner": f"FRIEND: {d(short)} SHORT", "tone": "bad", "on": d(T[last][1]), "for": 1.6}]},
            {"say": f"Your {small(save)} came in every day. {small(T[last][0]).capitalize()}. You win.",
             "cap": f"Your *{d(save)}* came in *every day.* *{d(T[last][0])}.* You win!",
             "add": [wk(last, at=0.12, only=YOU, climb=1.5), {"win": YOU, "on": "win"},
                     {"banner": f"YOU WIN, {d(T[last][0])} TO {d(T[last][1])}", "tone": "lead0", "on": "win", "for": 2.6}]},
            {"say": f"{'One' if skip == 1 else small(skip).capitalize()} fewer boba by day {small(before)}, and your friend wins.",
             "cap": f"*{skip} fewer boba* by day {before}, and *your friend wins.*",
             "add": [{"post": 1, "at": 0.0, "lines": ["I'm sorry.", "I said I'd win.", f"I was {d(short)} short."]},
                     {"skip": [cups(before) - j for j in range(skip)], "on": "fewer"},
                     {"banner": f"{skip} FEWER BOBA = FRIEND WINS", "tone": "lead1", "on": "fewer", "for": 9}]},
            {"say": f"Your pizza was one night. Your friend's boba was almost every day: {small(total * cls.BOBA)} dollars.",
             "cap": f"Your pizza was *one night.* Your friend's boba was *almost every day: {d(total * cls.BOBA)}.*",
             "add": [{"why": [f"PIZZA: {d(pizza)}", f"BOBA: {d(total * cls.BOBA)}"], "gap": 1.0, "at": 0.0}]},
            {"say": "Send this to the friend who never skips boba.", "nocap": True, "add": [{"end": 1, "at": 0.0}]},
        ]
        for b in beats:
            b["scene"] = "a"
        return {"id": cls.ID, "format": "bet", "series": "", "for": "", "cover_beat": 0,
                "title": f"{d(cls.DAY)} a day: first to {d(cls.GOAL)} wins",
                "hook": f"{d(cls.DAY)} a day for a week. First to save {d(cls.GOAL)} wins. Loser posts the apology.",
                "send": "Send this to the friend who never skips boba.", "ask": "Could your friend skip the boba for a week? 👇",
                "caption": [f"You each get {d(cls.DAY)} a day. You spend {d(cls.SPEND[YOU])} a day and save {d(save)}. "
                            f"Your friend spends {d(cls.SPEND[FRIEND])} a day, plus {d(cls.BOBA)} for each boba.",
                            f"{total} bobas at {d(cls.BOBA)} each cost your friend {d(total * cls.BOBA)}. "
                            f"{'One' if skip == 1 else skip} fewer boba by day {before} and your friend would have won.",
                            "", "Made-up friends, example numbers. Not advice."],
                "checks": [f"{cls.DAY} - {cls.SPEND[YOU]} == {save}", f"{cls.DAY} - {cls.SPEND[FRIEND]} == {left1}",
                           f"{total} * {cls.BOBA} == {total * cls.BOBA}", f"{T[before][FRIEND]} + {skip} * {cls.BOBA} >= {cls.GOAL}",
                           f"{T[before][YOU]} < {cls.GOAL}", f"{T[last][YOU]} >= {cls.GOAL}", f"{cls.GOAL} - {T[last][FRIEND]} == {short}"],
                "facts": [], **({"checked": cls.CHECKED} if cls.CHECKED else {}),
                "speed": 1.12, "music_styles": ["pop", "house"], "scenes": {"a": {
                    "type": "bet", "goal": cls.GOAL, "bill": 5, "big": 15, "unit": "DAY", "habit": "cup",
                    "names": ["You", "Best friend"], "pay": [cls.DAY, cls.DAY], "auto": save, "order": cls.BOBA,
                    "planTop": [d(cls.DAY), d(cls.DAY)], "per": ["a day", "a day"],
                    "plans": [[f"Spends {d(cls.SPEND[YOU])}", "saves the rest"], [f"Spends {d(cls.SPEND[FRIEND])}", f"+ {d(cls.BOBA)} per boba"]],
                    "hook": {"top": f"{d(cls.DAY)} a day for a week", "dare": f"First to {d(cls.GOAL)} wins.", "dareBar": [150, 780]}, "step": 1,
                    "end": ["Send this to", "the friend who", "never skips boba."]}}, "beats": beats}


# ---- bet-03: first to pay off a $500 card --------------------------------------------------------------------------
class Card500:
    ID = "bet-03"
    OWE = 500
    RATE = 2                  # example interest: 2% a month (about 24% a year) on what's left after the payment
    PAY = [25, 100]           # you: the example minimum; your friend: autopay every month
    BONUS = {1: ("gift", 175, "BIRTHDAY"), 4: ("refund", 150, "TAX REFUND")}     # your extra cash, paid in the same month
    CHECKED = {"by": "blind subagent", "date": "2026-12-23", "notes": "FIX then PASS: every month recomputed (pay, then 2% on what's left), the $15-more line, card mechanics vs Fed G.19/CFPB; why line now total paid in, ask, hook, rounding note fixed."}

    @classmethod
    def interest(cls, owed: int) -> int:
        return (owed * cls.RATE * 2 + 100) // 200                         # whole dollars, half up

    @classmethod
    def plan(cls, pay: list[int]) -> list[tuple]:
        owed, out, n = [cls.OWE, cls.OWE], [], 0
        while min(owed) > 0:
            n += 1
            ms = []
            for who in (YOU, FRIEND):
                p = min(pay[who], owed[who])
                owed[who] -= p
                ms.append((who, "pay", p))
                if who == YOU and n in cls.BONUS:
                    what, amt, label = cls.BONUS[n]
                    b = min(amt, owed[who])
                    owed[who] -= b
                    ms.append((who, what, b, {"prop": "check", "label": label}))
                i = cls.interest(owed[who])
                if i:
                    owed[who] += i
                    ms.append((who, "interest", -i))
            out.append((0, [m for m in ms if m[2]]))
        return out

    @classmethod
    def ledger(cls, pay: list[int] | None = None) -> list[dict]:
        """Each side's total is what they've paid off so far: $500 minus what they still owe."""
        return bet.tally(cls.plan(pay or cls.PAY))

    @classmethod
    def item(cls) -> dict:
        L = {w["week"]: w for w in cls.ledger()}
        T = {n: w["totals"] for n, w in L.items()}
        last = max(L)
        owes = cls.OWE - T[last][YOU]
        cash = {n: v[1] for n, v in cls.BONUS.items()}
        first_i = [-m["amt"] for m in L[1]["moves"] if m["what"] == "interest"]
        more = next(x for x in range(cls.PAY[YOU] + 5, 200, 5)
                    if max(w["totals"][YOU] for w in cls.ledger([x, cls.PAY[FRIEND]])) >= cls.OWE
                    and len(cls.ledger([x, cls.PAY[FRIEND]])) < last)
        alt = cls.ledger([more, cls.PAY[FRIEND]])
        by = [sum(m["amt"] for n in range(1, last) for m in L[n]["moves"] if m["who"] == k and m["amt"] > 0) for k in (YOU, FRIEND)]
        beats = [
            {"say": f"First to pay off a {say(cls.OWE)}-dollar card wins. Loser posts the apology.",
             "cap": f"First to pay off a {d(cls.OWE)} card wins. Loser posts the apology.", "nocap": True,
             "add": [{"hl": 0, "on": "first"}, {"hl": 1, "on": "loser"}]},
            {"say": f"You pay the {small(cls.PAY[YOU])}-dollar minimum, plus any extra cash.",
             "cap": f"You pay the *{d(cls.PAY[YOU])} minimum,* plus *any extra cash.*", "add": [{"plan": YOU, "at": 0.0}]},
            {"say": f"Your friend autopays {full(cls.PAY[FRIEND])} every month. Interest: {small(cls.RATE)} percent a month.",
             "cap": f"Your friend autopays *{d(cls.PAY[FRIEND])} every month.* Interest: *{cls.RATE}% a month.*",
             "add": [{"plan": FRIEND, "at": 0.0}]},
            {"say": f"Month one: birthday money. You pay {full(cls.PAY[YOU] + cash[1])}, and jump ahead.",
             "cap": f"Month 1: *birthday money.* You pay *{d(cls.PAY[YOU] + cash[1])},* and *jump ahead.*",
             "add": [wk(1, at=0.0), {"banner": f"INTEREST: {cls.RATE}% OF WHAT'S LEFT", "tone": "bad", "on": "jump", "for": 1.6}]},
            {"say": f"Then just the minimum. By month three, your friend's ahead, {say(T[3][1])} to {say(T[3][0])}.",
             "cap": f"Then *just the minimum.* Month 3: friend's ahead, *{d(T[3][1])}* to *{d(T[3][0])}.*",
             "add": [wk(2, at=0.0), wk(3, at=0.35)]},
            {"say": f"Month four: your tax refund. {full(cash[4]).capitalize()} more, and you're back in front.",
             "cap": f"Month 4: your *tax refund.* *{d(cash[4])} more,* and you're *back in front.*",
             "add": [wk(4, at=0.0), {"banner": "YOU TAKE THE LEAD", "tone": "lead0", "on": "front", "for": 1.5}]},
            {"say": f"Month five: back to the minimum. Your friend's hundred lands again.",
             "cap": f"Month 5: *back to the minimum.* Your friend's *{d(cls.PAY[FRIEND])} lands again.*",
             "add": [wk(5, at=0.0), {"banner": "FRIEND TAKES THE LEAD", "tone": "lead1", "on": "lands", "for": 1.6}]},
            {"say": f"Month six: your friend pays the last {small(cls.OWE - T[last - 1][FRIEND])}. Card cleared. Your friend wins.",
             "cap": f"Month {last}: friend pays *the last {d(cls.OWE - T[last - 1][FRIEND])}.* *Card cleared.* Your friend wins.",
             "add": [wk(last, at=0.0, only=FRIEND, late=0.25, climb=1.3), {"win": FRIEND, "on": "wins"},
                     {"banner": "FRIEND: CARD PAID OFF", "tone": "lead1", "on": "cleared", "for": 2.4}]},
            {"say": f"You? Still owe {say(owes)}.",
             "cap": f"You? *Still owe {d(owes)}.*",
             "add": [wk(last, at=0.0, only=YOU), {"banner": f"YOU STILL OWE {d(owes)}", "tone": "bad", "on": "owe", "for": 9}]},
            {"say": f"Just {small(more - cls.PAY[YOU])} more a month, and you'd have won in month {small(len(alt))}.",
             "cap": f"Just *{d(more - cls.PAY[YOU])} more a month,* and you'd have won in *month {len(alt)}.*",
             "add": [{"post": 1, "at": 0.0, "lines": ["I'm sorry.", "Mostly the minimum.", f"I still owe {d(owes)}."]}]},
            {"say": f"By month {small(last - 1)}, your friend had paid in {say(by[FRIEND])}. You'd paid in {say(by[YOU])}, extra cash and all.",
             "cap": f"By month {last - 1}, your friend had paid in *{d(by[FRIEND])}.* You'd paid in *{d(by[YOU])},* extra cash and all.",
             "add": [{"why": [f"{d(cls.PAY[YOU])} + EXTRA", f"{d(cls.PAY[FRIEND])} A MONTH"], "gap": 1.0, "at": 0.0}]},
            {"say": "Send this to the friend who only pays the minimum.", "nocap": True, "add": [{"end": 1, "at": 0.0}]},
        ]
        for b in beats:
            b["scene"] = "a"
        return {"id": cls.ID, "format": "bet", "series": "", "for": "", "cover_beat": 0,
                "title": f"First to pay off {d(cls.OWE)} wins",
                "hook": f"Same rate, same {d(cls.OWE)} owed. First to pay it off wins. Loser posts the apology.",
                "send": "Send this to the friend who only pays the minimum.", "ask": "Minimum or $100 autopay? 👇",
                "caption": [f"You both owe {d(cls.OWE)} on a card at an example {cls.RATE}% a month (about {cls.RATE * 12}% a year). "
                            f"You pay the {d(cls.PAY[YOU])} minimum plus birthday and tax refund money. Your friend autopays {d(cls.PAY[FRIEND])} a month.",
                            f"Your friend clears it in month {last}. You still owe {d(owes)}. "
                            f"{d(more)} a month instead of {d(cls.PAY[YOU])} would have cleared yours in month {len(alt)}.",
                            "", "Made-up friends, example numbers, interest rounded to the dollar. Not advice."],
                "checks": [f"{cls.PAY[YOU]} + {cash[1]} == {cls.PAY[YOU] + cash[1]}", f"{cls.OWE} - {T[last][YOU]} == {owes}",
                           f"{T[last][FRIEND]} == {cls.OWE}", f"{first_i[0]} == round({cls.OWE - cls.PAY[YOU] - cash[1]} * {cls.RATE} / 100)",
                           f"{more} - {cls.PAY[YOU]} == {more - cls.PAY[YOU]}", f"{alt[-1]['totals'][YOU]} == {cls.OWE}",
                           f"{alt[-1]['totals'][FRIEND]} < {cls.OWE}", f"{by[FRIEND]} == {last - 1} * {cls.PAY[FRIEND]}",
                           f"{by[YOU]} == {last - 1} * {cls.PAY[YOU]} + {cash[1]} + {cash[4]}"],
                "facts": [], **({"checked": cls.CHECKED} if cls.CHECKED else {}),
                "speed": 1.12, "music_styles": ["pop", "house"], "scenes": {"a": {
                    "type": "bet", "goal": cls.OWE, "bill": 50, "calm": 20, "step": 1, "unit": "MONTH",
                    "names": ["You paid off", "Friend paid off"], "nameSize": 36, "pay": cls.PAY, "auto": cls.PAY[YOU], "order": 0,
                    "planTop": [d(cls.PAY[YOU]), d(cls.PAY[FRIEND])], "per": ["a month", "a month"],
                    "plans": [["the minimum", "+ extra cash"], ["autopay", "every month"]],
                    "hook": {"top": f"You both owe {d(cls.OWE)} on a card", "dare": "First to pay it off wins.", "dareSize": 74, "dareBar": [70, 940]},
                    "end": ["Send this to", "the friend who only", "pays the minimum."]}}, "beats": beats}


def _card_lag(m: dict, w: dict) -> float:
    return {"pay": 0.12, "gift": 0.5, "refund": 0.5, "interest": 0.95}[m["what"]] + (0.06 if m["who"] == FRIEND else 0)


def _lag(m: dict, w: dict) -> float:
    return 0.12 + (0.1 * w["orders"] if m["what"] == "left" else 0)


EPISODES = [bet.Episode(Week20.ID, Week20.ledger, Week20.item, {"left", "save"}, _lag, hit=("pizza",), bell=()),
            bet.Episode(Card500.ID, Card500.ledger, Card500.item, {"pay", "gift", "refund", "interest"}, _card_lag, hit=(), bell=("gift", "refund"))]
