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


# ---- every episode (fs/bet_eps.py adds them after bet-01) ------------------------------------------------------------
import pytest  # noqa: E402

from fs import bet_eps  # noqa: E402

EPS = list(bet.registry().values())


@pytest.mark.parametrize("ep", EPS, ids=lambda e: e.id)
def test_episode_rules(ep):
    """Nobody reaches the goal before the last period, exactly one side does then, and the lead swaps at least twice."""
    it = ep.item()
    goal = it["scenes"]["a"]["goal"]
    *early, last = ep.ledger()
    assert all(max(w["totals"]) < goal for w in early)
    assert max(last["totals"]) >= goal > min(last["totals"])
    assert len(bet.swaps(ep.ledger())) >= 2


@pytest.mark.parametrize("ep", EPS, ids=lambda e: e.id)
def test_episode_screen_and_captions_come_from_the_ledger(ep):
    it = ep.item()
    s = bet.timeline(it, make.rough_voices(it), make.track_for(it))["scenes"][0]   # asserts each move's running total
    final = ep.ledger()[-1]["totals"]
    assert {m["who"]: m["after"] for m in s["cfg"]["moves"]} == {0: final[0], 1: final[1]}
    for e in (e for e in s["els"] if "banner" in e):
        assert not [w for w in s["cfg"]["weeks"] if e["t"] < w["t"] < e["t"] + e["for"] - 0.01], e["banner"]
    cfg = it["scenes"]["a"]
    known = {cfg["goal"], *cfg["pay"]} | {int(x) for c in it["checks"] for x in re.findall(r"\d+", c)}
    known |= {w["orders_total"] * cfg["order"] for w in ep.ledger()}          # the habit's running cost
    for w in ep.ledger():
        known |= set(w["totals"]) | {abs(m["amt"]) for m in w["moves"]} | {it["scenes"]["a"]["goal"] - x for x in w["totals"]}
    text = [b.get("cap", "") for b in it["beats"]] + [e.get("banner", "") for b in it["beats"] for e in b.get("add", [])] + it["caption"]
    for line in text:
        for x in re.findall(r"\$([\d,]+)", line):
            assert int(x.replace(",", "")) in known, (x, line)


def test_week20_ledger_re_added_by_hand():
    you = friend = 0
    seen = []
    for day, boba in enumerate([0, 1, 1, 1, 1, 2, 2], 1):
        you += 20 - 8 - (25 if day == 4 else 0)
        friend += 20 - 5 - 7 * boba
        seen.append([you, friend])
    assert [w["totals"] for w in bet_eps.Week20.ledger()] == seen
    assert seen[-1] == [59, 49] and seen[5] == [47, 48]
    assert bet.swaps(bet_eps.Week20.ledger()) == [2, 4, 7]


def test_week20_one_fewer_boba_by_day_six_flips_it(monkeypatch):
    W = bet_eps.Week20
    fewer = list(W.BOBAS)
    fewer[5] -= 1
    monkeypatch.setattr(W, "BOBAS", fewer)
    day6 = W.ledger()[5]["totals"]
    assert day6[bet.FRIEND] >= W.GOAL > day6[bet.YOU]        # your friend gets there on day 6, before you
    assert all(max(w["totals"]) < W.GOAL for w in W.ledger()[:5])


def test_card500_ledger_re_added_by_hand():
    """Pay (plus any extra cash), then 2% interest on what's left, rounded half up to the dollar; totals are what's paid off."""
    owed, seen = [500, 500], []
    extra = {1: 175, 4: 150}
    for month in range(1, 7):
        for k, pay in enumerate([25 + extra.get(month, 0), 100]):
            owed[k] -= min(pay, owed[k])
            owed[k] += int(owed[k] * 0.02 + 0.5 + 1e-9)
        seen.append([500 - owed[0], 500 - owed[1]])
    assert [w["totals"] for w in bet_eps.Card500.ledger()] == seen
    assert seen[-1] == [454, 500] and bet.swaps(bet_eps.Card500.ledger()) == [3, 4, 5]


def test_card500_fifteen_more_a_month_wins_in_month_five():
    alt = bet_eps.Card500.ledger([40, 100])
    assert len(alt) == 5 and alt[-1]["totals"][bet.YOU] == 500 > alt[-1]["totals"][bet.FRIEND]
    assert len(bet_eps.Card500.ledger([35, 100])) == 6          # $10 more only ties


def test_winter8_ledger_re_added_by_hand():
    you = friend = 0
    seen = []
    for week, orders in enumerate([0, 1, 2, 2, 2, 2, 3, 3], 1):
        you += 70 - (150 if week == 4 else 0)
        friend += 90 - 25 * orders
        seen.append([you, friend])
    assert [w["totals"] for w in bet_eps.Winter8.ledger()] == seen
    assert seen[-1] == [410, 345] and seen[6] == [340, 330]
    assert bet.swaps(bet_eps.Winter8.ledger()) == [3, 4, 7]
    assert bet_eps.Winter8.ledger()[-1]["orders_total"] * 25 == 375


def test_winter8_one_fewer_delivery_in_week_seven_flips_it(monkeypatch):
    W = bet_eps.Winter8
    fewer = list(W.ORDERS)
    fewer[6] -= 1
    monkeypatch.setattr(W, "ORDERS", fewer)
    wk7 = W.ledger()[6]["totals"]
    assert wk7[bet.FRIEND] >= W.GOAL > wk7[bet.YOU]          # your friend gets there in week 7, before you
    assert all(max(w["totals"]) < W.GOAL for w in W.ledger()[:6])


def test_takeout5_ledger_re_added_by_hand():
    you = friend = 0
    seen = []
    for week, orders in enumerate([0, 1, 2, 3, 4], 1):
        you += 60 - (100 if week == 3 else 0)
        friend += 65 - 15 * orders
        seen.append([you, friend])
    assert [w["totals"] for w in bet_eps.Takeout5.ledger()] == seen
    assert seen == [[60, 65], [120, 115], [80, 150], [140, 170], [200, 175]]
    assert bet.swaps(bet_eps.Takeout5.ledger()) == [2, 3, 5]
    assert bet_eps.Takeout5.ledger()[-1]["orders_total"] * 15 == 150


def test_takeout5_one_fewer_takeout_in_week_four_flips_it(monkeypatch):
    W = bet_eps.Takeout5
    fewer = list(W.ORDERS)
    fewer[3] -= 1
    monkeypatch.setattr(W, "ORDERS", fewer)
    wk4 = W.ledger()[3]["totals"]
    assert wk4[bet.FRIEND] >= W.GOAL > wk4[bet.YOU]          # your friend gets there in week 4, before you
    assert all(max(w["totals"]) < W.GOAL for w in W.ledger()[:3])
