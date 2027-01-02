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


# ---- bet-04: the winter bet, eight weeks of cold nights and deliveries ---------------------------------------------
class Winter8:
    ID = "bet-04"
    GOAL = 350
    SAVE = 70                 # you: into savings every week
    LEFT, ORDER = 90, 25      # your friend: left at the end of a week with no delivery; the price of one delivery
    ORDERS = [0, 1, 2, 2, 2, 2, 3, 3]                 # your friend's deliveries, week 1 on
    EXTRA = {4: [(YOU, "battery", -150, {"prop": "bill", "label": "CAR BATTERY"})]}
    CHECKED = None            # dropped Dec 29: disputed after a fix on two days (banner timing); never built. Write a new episode instead

    @classmethod
    def ledger(cls) -> list[dict]:
        return bet.tally([(k, [(FRIEND, "left", cls.LEFT - cls.ORDER * k), (YOU, "save", cls.SAVE), *cls.EXTRA.get(n, [])])
                          for n, k in enumerate(cls.ORDERS, 1)])

    @classmethod
    def item(cls) -> dict:
        L = {w["week"]: w for w in cls.ledger()}
        T = {n: w["totals"] for n, w in L.items()}
        last = max(L)
        before = last - 1
        short, need = cls.GOAL - T[last][FRIEND], cls.GOAL - T[before][FRIEND]
        skip = -(-need // cls.ORDER)                     # fewer deliveries in the week before that would have won it
        battery = -cls.EXTRA[4][0][2]
        bags = lambda n: L[n]["orders_total"]             # noqa: E731
        total = bags(last)
        k = lambda n: L[n]["orders"]                      # noqa: E731
        num = lambda n: "One" if n == 1 else small(n).capitalize()    # noqa: E731
        beats = [
            {"say": f"Eight weeks of winter. First to save {full(cls.GOAL)} dollars wins. Loser posts the apology.",
             "cap": f"8 weeks of winter. First to save {d(cls.GOAL)} wins. Loser posts the apology.", "nocap": True,
             "add": [{"hl": 0, "on": "first"}, {"hl": 1, "on": "loser"}]},
            {"say": f"You save {small(cls.SAVE)} dollars every week.",
             "cap": f"You save *{d(cls.SAVE)} every week.*", "add": [{"plan": YOU, "at": 0.0}]},
            {"say": f"Your friend has {small(cls.LEFT)} left each week, minus {small(cls.ORDER)} for each delivery.",
             "cap": f"Your friend has *{d(cls.LEFT)} left each week,* minus *{d(cls.ORDER)} for each delivery.*",
             "add": [{"plan": FRIEND, "at": 0.0}]},
            {"say": f"Week one: no delivery. Your friend's ahead, {small(T[1][1])} to {small(T[1][0])}.",
             "cap": f"Week 1: *no delivery.* Friend's ahead, *{d(T[1][1])}* to *{d(T[1][0])}.*", "add": [wk(1, at=0.0)]},
            {"say": f"Weeks two and three: it gets cold, and the orders start. You lead, {say(T[3][0])} to {say(T[3][1])}.",
             "cap": f"Weeks 2 and 3: *it gets cold,* and the orders start. You lead, *{d(T[3][0])}* to *{d(T[3][1])}.*",
             "add": [wk(2, at=0.0), wk(3, at=0.3)]},
            {"say": f"Week four: your car battery dies. {full(battery).capitalize()} dollars, gone. Your friend takes the lead.",
             "cap": f"Week 4: your *car battery dies.* *{d(battery)},* gone. *Friend takes the lead.*",
             "add": [wk(4, at=0.0, extra=0.55), {"banner": f"YOU: CAR BATTERY −{d(battery)}", "tone": "bad", "on": d(battery), "for": 1.6},
                     {"banner": "FRIEND TAKES THE LEAD", "tone": "lead1", "on": "lead", "for": 1.6}]},
            {"say": f"Weeks five and six: more cold nights. {small(bags(6)).capitalize()} deliveries so far, at {small(cls.ORDER)} dollars each: {say(bags(6) * cls.ORDER)}.",
             "cap": f"Weeks 5 and 6: *more cold nights.* *{bags(6)} deliveries* so far, at *{d(cls.ORDER)} each: {d(bags(6) * cls.ORDER)}.*",
             "add": [wk(5, at=0.0), wk(6, at=0.25), {"bags": 1, "on": "deliveries", "for": 2.6},
                     {"banner": f"{bags(6)} DELIVERIES × {d(cls.ORDER)} = {d(bags(6) * cls.ORDER)}", "tone": "bad", "on": d(bags(6) * cls.ORDER), "for": 2.0}]},
            {"say": f"Week {small(before)}: {small(k(before))} deliveries. You're back in front, {say(T[before][0])} to {say(T[before][1])}. You need {small(cls.GOAL - T[before][0])}. Your friend needs {small(need)}.",
             "cap": f"Week {before}: *{k(before)} deliveries.* You're *back in front,* *{d(T[before][0])}* to *{d(T[before][1])}.* You need *{d(cls.GOAL - T[before][0])}.* Friend needs *{d(need)}.*",
             "add": [wk(before, at=0.0), {"tense": 1, "at": 0.45},
                     {"banner": f"YOU NEED {d(cls.GOAL - T[before][0])}. FRIEND NEEDS {d(need)}.", "tone": "plain", "on": "need", "for": 2.6}]},
            {"say": f"Week {small(last)}: {small(k(last))} deliveries. Your friend saves just {small(L[last]['moves'][0]['amt'])} dollars. {say(T[last][1]).capitalize()}, {small(short)} short.",
             "cap": f"Week {last}: *{k(last)} deliveries.* Friend saves *just {d(L[last]['moves'][0]['amt'])}.* *{d(T[last][1])},* *{d(short)} short.*",
             "add": [wk(last, at=0.0, only=FRIEND, late=0.6),
                     {"banner": f"FRIEND: {d(short)} SHORT", "tone": "bad", "on": "short.", "for": 1.6}]},
            {"say": f"Your {small(cls.SAVE)} came in every week. {say(T[last][0]).capitalize()}. You win.",
             "cap": f"Your *{d(cls.SAVE)}* came in *every week.* *{d(T[last][0])}.* You win!",
             "add": [wk(last, at=0.12, only=YOU, climb=1.5), {"win": YOU, "on": "win"},
                     {"banner": f"YOU WIN, {d(T[last][0])} TO {d(T[last][1])}", "tone": "lead0", "on": "win", "for": 2.6}]},
            {"say": f"{num(skip)} fewer {'delivery' if skip == 1 else 'deliveries'} in week {small(before)}, and your friend would have won.",
             "cap": f"*{skip} fewer {'delivery' if skip == 1 else 'deliveries'}* in week {before}, and *your friend would have won.*",
             "add": [{"post": 1, "at": 0.0, "lines": ["I'm sorry.", "I said I'd win.", f"I was {d(short)} short."]},
                     {"skip": [bags(before) - j for j in range(skip)], "on": "fewer"},
                     {"banner": f"{skip} FEWER IN WEEK {before} = FRIEND WOULD'VE WON", "tone": "lead1", "on": "fewer", "for": 2.6}]},
            {"say": f"Your car battery was one week. Your friend's deliveries were almost every week: {say(total * cls.ORDER)} dollars.",
             "cap": f"Your car battery was *one week.* Your friend's deliveries were *almost every week: {d(total * cls.ORDER)}.*",
             "add": [{"why": [f"CAR: {d(battery)}", f"ORDERS: {d(total * cls.ORDER)}"], "gap": 1.0, "at": 0.0}]},
            {"say": "Send this to the friend who orders in when it's cold.", "nocap": True, "add": [{"end": 1, "at": 0.0}]},
        ]
        for b in beats:
            b["scene"] = "a"
        return {"id": cls.ID, "format": "bet", "series": "", "for": "", "cover_beat": 0,
                "title": f"8 weeks: first to save {d(cls.GOAL)} wins",
                "hook": f"Eight weeks of winter. First to save {d(cls.GOAL)} wins. Loser posts the apology.",
                "send": "Send this to the friend who orders in when it's cold.", "ask": "Could your friend skip just one delivery? 👇",
                "caption": [f"Eight weeks. You save {d(cls.SAVE)} every week. Your friend has {d(cls.LEFT)} left each week, "
                            f"minus {d(cls.ORDER)} for each delivery. In week 4 your car battery costs you {d(battery)}.",
                            f"{total} deliveries at {d(cls.ORDER)} each cost your friend {d(total * cls.ORDER)}. "
                            f"{num(skip)} fewer in week {before} and your friend would have won.",
                            "", "Made-up friends, example numbers. Not advice."],
                "checks": [f"{cls.LEFT} - {cls.ORDER} * {k(last)} == {L[last]['moves'][0]['amt']}",
                           f"{total} * {cls.ORDER} == {total * cls.ORDER}", f"{T[before][FRIEND]} + {skip} * {cls.ORDER} >= {cls.GOAL}",
                           f"{T[before][YOU]} < {cls.GOAL}", f"{T[last][YOU]} >= {cls.GOAL}", f"{cls.GOAL} - {T[last][FRIEND]} == {short}",
                           f"{cls.GOAL} - {T[before][YOU]} == {cls.GOAL - T[before][YOU]}", f"{bags(6)} * {cls.ORDER} == {bags(6) * cls.ORDER}"],
                "facts": [], **({"checked": cls.CHECKED} if cls.CHECKED else {}),
                "speed": 1.12, "music_styles": ["pop", "house"], "scenes": {"a": {
                    "type": "bet", "goal": cls.GOAL, "bill": 25, "big": 70, "unit": "WEEK", "habit": "bag",
                    "names": ["You", "Best friend"], "pay": [cls.SAVE, cls.LEFT], "auto": cls.SAVE, "order": cls.ORDER,
                    "planTop": [d(cls.SAVE), d(cls.LEFT)], "per": ["a week", "a week"],
                    "plans": [["Saves it", "every week"], ["Left over,", f"− {d(cls.ORDER)} per delivery"]],
                    "hook": {"top": "Eight weeks of winter", "dare": f"First to {d(cls.GOAL)} wins.", "dareBar": [150, 780]}, "step": 5,
                    "end": ["Send this to the", "friend who orders", "in when it's cold."]}}, "beats": beats}


# ---- bet-05: five weeks of January, takeout vs a phone repair -----------------------------------------------------
class Takeout5:
    ID = "bet-05"
    GOAL = 180
    SAVE = 60                 # you: into savings every week
    LEFT, ORDER = 65, 15      # your friend: left at the end of a week with no takeout; the price of one takeout
    ORDERS = [0, 1, 2, 3, 4]                          # your friend's takeouts, week 1 on
    EXTRA = {3: [(YOU, "repair", -100, {"prop": "bill", "label": "PHONE SCREEN"})]}
    CHECKED = None            # Jan 2, 2027: math passed twice; wording disputed after one fix (these fixes applied), so not built. Next attempt: a fresh two-pass check

    @classmethod
    def ledger(cls) -> list[dict]:
        return bet.tally([(k, [(FRIEND, "left", cls.LEFT - cls.ORDER * k), *cls.EXTRA.get(n, []), (YOU, "save", cls.SAVE)])   # an event lands before that week's save
                          for n, k in enumerate(cls.ORDERS, 1)])

    @classmethod
    def item(cls) -> dict:
        L = {w["week"]: w for w in cls.ledger()}
        T = {n: w["totals"] for n, w in L.items()}
        last = max(L)
        before = last - 1
        short, need = cls.GOAL - T[last][FRIEND], cls.GOAL - T[before][FRIEND]
        skip = -(-need // cls.ORDER)                     # fewer takeouts in the week before that would have won it
        repair = -cls.EXTRA[3][0][2]
        total = L[last]["orders_total"]
        k = lambda n: L[n]["orders"]                      # noqa: E731
        amt = lambda n: full(n) if 100 <= n < 200 else (say(n) if n >= 200 else small(n))    # noqa: E731
        num = lambda n: "One" if n == 1 else small(n).capitalize()    # noqa: E731
        saved = L[last]["moves"][0]["amt"]
        beats = [
            {"say": f"You and your best friend. {small(last).capitalize()} weeks. First to save {amt(cls.GOAL)} wins. Loser posts the apology.",
             "cap": f"You and your best friend. {last} weeks. First to save {d(cls.GOAL)} wins. Loser posts the apology.", "nocap": True,
             "add": [{"hl": 0, "on": "first"}, {"hl": 1, "on": "loser"}]},
            {"say": f"You save {small(cls.SAVE)} dollars every week.",
             "cap": f"You save *{d(cls.SAVE)} every week.*", "add": [{"plan": YOU, "at": 0.0}]},
            {"say": f"Your friend saves what's left: {small(cls.LEFT)} a week, minus {small(cls.ORDER)} per takeout.",
             "cap": f"Your friend saves *what's left: {d(cls.LEFT)} a week,* minus *{d(cls.ORDER)} per takeout.*",
             "add": [{"plan": FRIEND, "on": d(cls.ORDER)}]},
            {"say": f"Week one: no takeout. Your friend's ahead, {amt(T[1][1])} to {amt(T[1][0])}.",
             "cap": f"Week 1: *no takeout.* Your friend's ahead, *{d(T[1][1])}* to *{d(T[1][0])}.*", "add": [wk(1, at=0.0)]},
            {"say": f"Week two: one takeout for your friend. You lead, {amt(T[2][0])} to {amt(T[2][1])}.",
             "cap": f"Week 2: *1 takeout* for your friend. You lead, *{d(T[2][0])}* to *{d(T[2][1])}.*", "add": [wk(2, at=0.0)]},
            {"say": f"Week three: {small(k(3))} takeouts for your friend. Your phone screen cracks. {amt(repair).capitalize()} dollars to fix. Your friend takes the lead, {amt(T[3][1])} to {amt(T[3][0])}.",
             "cap": f"Week 3: *{k(3)} takeouts.* Your *phone screen cracks.* *{d(repair)}* to fix. *Friend takes the lead,* *{d(T[3][1])}* to *{d(T[3][0])}.*",
             "add": [wk(3, at=0.06, only=FRIEND), wk(3, at=0.52, only=YOU, extra=0.5), {"banner": "FRIEND TAKES THE LEAD", "tone": "lead1", "on": "lead,", "for": 1.6}]},
            {"say": f"Week four: {small(k(before))} takeouts. {amt(T[before][1]).capitalize()} to {amt(T[before][0])}. Your friend needs {small(need)}. You need {small(cls.GOAL - T[before][0])}.",
             "cap": f"Week {before}: *{k(before)} takeouts.* *{d(T[before][1])}* to *{d(T[before][0])}.* Friend needs *{d(need)}.* You need *{d(cls.GOAL - T[before][0])}.*",
             "add": [wk(before, at=0.0), {"tense": 1, "at": 0.5},
                     {"banner": f"FRIEND NEEDS {d(need)}. YOU NEED {d(cls.GOAL - T[before][0])}.", "tone": "plain", "on": d(cls.GOAL - T[before][0]) + ".", "for": 2.2}]},
            {"say": f"Week five: {small(k(last))} takeouts. Your friend saves just {small(saved)} dollars. {amt(T[last][1]).capitalize()}, {small(short)} short.",
             "cap": f"Week {last}: *{k(last)} takeouts.* Friend saves *just {d(saved)}.* *{d(T[last][1])},* *{d(short)} short.*",
             "add": [wk(last, at=0.0, only=FRIEND, late=0.55),
                     {"banner": f"FRIEND: {d(short)} SHORT", "tone": "bad", "on": "short.", "for": 1.6}]},
            {"say": f"Your {small(cls.SAVE)} came in every week. {amt(T[last][0]).capitalize()}. You win.",
             "cap": f"Your *{d(cls.SAVE)}* came in *every week.* *{d(T[last][0])}.* You win!",
             "add": [wk(last, at=0.12, only=YOU, climb=1.5), {"win": YOU, "on": "win"}]},
            {"say": f"Your friend posts the apology. {num(skip)} fewer takeout{'' if skip == 1 else 's'} in week {small(before)}, and your friend would have won.",
             "cap": f"Your friend *posts the apology.* *{skip} fewer takeout{'' if skip == 1 else 's'}* in week {before}, and *your friend would have won.*",
             "add": [{"post": 1, "at": 0.0, "lines": ["I'm sorry.", f"I was {d(short)} short."]},
                     {"skip": [L[before]["orders_total"] - j for j in range(skip)], "on": "fewer"},
                     {"banner": f"{skip} FEWER IN WEEK {before} = FRIEND WOULD'VE WON", "tone": "lead1", "on": "won.", "for": 2.0}]},
            {"say": "Send this to the friend who orders takeout every week.", "nocap": True, "add": [{"end": 1, "at": 0.0}]},
        ]
        for b in beats:
            b["scene"] = "a"
        return {"id": cls.ID, "format": "bet", "series": "", "for": "", "cover_beat": 0,
                "title": f"{last} weeks: first to save {d(cls.GOAL)} wins",
                "hook": f"You and your best friend. {last} weeks. First to save {d(cls.GOAL)} wins. Loser posts the apology.",
                "send": "Send this to the friend who orders takeout every week.", "ask": "Could your friend skip one takeout? 👇",
                "caption": [f"{num(last)} weeks. You save {d(cls.SAVE)} every week. Your friend saves what's left: {d(cls.LEFT)} a week, "
                            f"minus {d(cls.ORDER)} per takeout. In week 3, fixing your cracked phone screen costs you {d(repair)}.",
                            f"{total} takeouts at {d(cls.ORDER)} each cost your friend {d(total * cls.ORDER)}. "
                            f"{num(skip)} fewer in week {before} and your friend would have won.",
                            "", "Made-up friends, example numbers. Not advice."],
                "checks": [f"{cls.LEFT} - {cls.ORDER} * {k(last)} == {saved}",
                           f"{total} * {cls.ORDER} == {total * cls.ORDER}", f"{T[before][FRIEND]} + {skip} * {cls.ORDER} >= {cls.GOAL}",
                           f"{T[before][YOU]} < {cls.GOAL}", f"{T[last][YOU]} >= {cls.GOAL}", f"{cls.GOAL} - {T[last][FRIEND]} == {short}",
                           f"{cls.GOAL} - {T[before][YOU]} == {cls.GOAL - T[before][YOU]}", f"{cls.GOAL} - {T[before][FRIEND]} == {need}"],
                "facts": [], **({"checked": cls.CHECKED} if cls.CHECKED else {}),
                "speed": 1.12, "music_styles": ["pop", "house"], "scenes": {"a": {
                    "type": "bet", "goal": cls.GOAL, "bill": 20, "big": 60, "unit": "WEEK", "habit": "bag",
                    "names": ["You", "Best friend"], "pay": [cls.SAVE, cls.LEFT], "auto": cls.SAVE, "order": cls.ORDER,
                    "planTop": [d(cls.SAVE), d(cls.LEFT)], "per": ["a week", "a week"],
                    "plans": [["Saves it", "every week"], ["Saves what's left,", f"− {d(cls.ORDER)} per takeout"]],
                    "hook": {"top": "You and your best friend", "dare": f"First to {d(cls.GOAL)} wins.", "dareBar": [150, 780]}, "step": 5,
                    "end": ["Send this to the", "friend who orders", "takeout every week."]}}, "beats": beats}


def _card_lag(m: dict, w: dict) -> float:
    return {"pay": 0.12, "gift": 0.5, "refund": 0.5, "interest": 0.95}[m["what"]] + (0.06 if m["who"] == FRIEND else 0)


def _lag(m: dict, w: dict) -> float:
    return 0.12 + (0.1 * w["orders"] if m["what"] == "left" else 0)


EPISODES = [bet.Episode(Week20.ID, Week20.ledger, Week20.item, {"left", "save"}, _lag, hit=("pizza",), bell=()),
            bet.Episode(Card500.ID, Card500.ledger, Card500.item, {"pay", "gift", "refund", "interest"}, _card_lag, hit=(), bell=("gift", "refund")),
            bet.Episode(Winter8.ID, Winter8.ledger, Winter8.item, {"left", "save"}, _lag, hit=("battery",), bell=()),
            bet.Episode(Takeout5.ID, Takeout5.ledger, Takeout5.item, {"left", "save"}, _lag, hit=("repair",), bell=())]
