"""The Bet (sample): every total adds up, the lead swaps, the counterfactual is true, and the script matches the ledger."""
import re

from fs import bet, make


def test_ledger_re_added_by_hand():
    you = friend = 0
    seen = []
    for week, orders in enumerate([0, 0, 0, 1, 2, 2, 2, 2, 1, 2, 4], 1):
        you += 75 + {4: -120, 6: 300}.get(week, 0)
        friend += 100 - 20 * orders + {8: 200}.get(week, 0)
        seen.append([you, friend])
    assert [w["totals"] for w in bet.ledger()] == seen
    assert seen[-1] == [1005, 980]


def test_nobody_reaches_the_goal_early_and_one_does_at_the_end():
    *early, last = bet.ledger()
    assert all(max(w["totals"]) < bet.GOAL for w in early)
    assert last["totals"][bet.YOU] >= bet.GOAL > last["totals"][bet.FRIEND]


def test_lead_swaps_at_least_twice_and_the_plans_are_affordable():
    assert bet.swaps(bet.ledger()) == [6, 8, 11]
    assert bet.AUTO < bet.PAY[bet.YOU] and bet.LEFT < bet.PAY[bet.FRIEND]


def test_two_fewer_orders_by_week_ten_flip_the_result(monkeypatch):
    fewer = list(bet.ORDERS)
    fewer[9] -= 2
    monkeypatch.setattr(bet, "ORDERS", fewer)
    w10 = bet.ledger()[9]["totals"]
    assert w10[bet.FRIEND] >= bet.GOAL > w10[bet.YOU]
    fewer[9] += 1                                   # one fewer isn't enough
    assert max(bet.ledger()[9]["totals"]) < bet.GOAL


def test_screen_totals_are_ledger_totals_and_on_words_exist():
    it = bet.item()
    tl = bet.timeline(it, make.rough_voices(it), make.track_for(it))   # asserts each move's running total
    last = {m["who"]: m["after"] for m in tl["scenes"][0]["cfg"]["moves"]}
    assert last == {0: 1005, 1: 980}


def test_every_caption_amount_comes_from_the_ledger():
    known = {bet.GOAL, bet.AUTO, bet.ORDER, *bet.PAY, 40}
    for w in bet.ledger():
        known |= set(w["totals"]) | {abs(m["amt"]) for m in w["moves"]}
    for b in bet.item()["beats"]:
        for x in re.findall(r"\$([\d,]+)", b.get("cap", "")):
            assert int(x.replace(",", "")) in known, (x, b["cap"])


def test_a_banner_never_shows_over_another_week():
    it = bet.item()
    s = bet.timeline(it, make.rough_voices(it), make.track_for(it))["scenes"][0]
    for e in (e for e in s["els"] if "banner" in e):
        assert not [w for w in s["cfg"]["weeks"] if e["t"] < w["t"] < e["t"] + e["for"] - 0.01], e["banner"]


def test_the_last_frame_is_the_cover_and_it_joins_the_build():
    from fs import build, items
    it = items.get("bet-01")
    info = build.post_info(it, {"seconds": 47.0, "music": "house-1"})
    assert it["cover_beat"] == 0 and info["format"] == "bet" and "$1,000" in info["title"] and "Not advice" in info["why"]
