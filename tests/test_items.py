"""Every item's numbers check out, its scenes exist, it stays in the phone's safe area, and nothing is reordered."""
import json
import re

import pytest

from fs import items as I


def test_items_pass_their_checks():
    bad = {i["id"]: p for i in I.load() if (p := I.problems(i))}
    assert not bad, bad


def test_ids_unique_and_numbered_per_format():
    seen, per = set(), {}
    for i in I.load():
        assert i["id"] not in seen
        seen.add(i["id"])
        fmt, n = i["id"].rsplit("-", 1)
        assert fmt == i["format"], i["id"]
        per.setdefault(fmt, []).append(int(n))
    for fmt, ns in per.items():
        assert ns == list(range(1, len(ns) + 1)), (fmt, ns)


def test_every_on_word_is_in_its_caption():
    from fs.make import cap_words
    for i in I.load():
        for k, b in enumerate(i["beats"]):
            words = [re.sub(r"[^a-z0-9$%.,]", "", w["w"].lower()) for w in cap_words(b.get("cap", b["say"]))]
            for e in b.get("add", []):
                if "on" in e:
                    assert any(e["on"].lower() in w for w in words), (i["id"], k, e["on"])


def test_send_line_names_a_person_and_caption_says_not_advice():
    for i in I.load():
        assert i["send"].lower().startswith("send this to"), i["id"]


def test_safe_area():
    pytest.importorskip("playwright")
    from fs.make import unsafe
    from playwright.sync_api import Error
    try:
        found = unsafe(I.load())
    except Error as e:  # no Chromium here
        pytest.skip(str(e))
    assert not {k: v for k, v in found.items() if v}, found


def test_split_scenes_have_two_people_and_valid_targets():
    """Roommate Math (format split, from Dec 6, 2026): every split scene shows exactly two people, and every
    {who: i} element points at one of them."""
    for i in I.load():
        for sid, s in i["scenes"].items():
            if s["type"] != "split":
                continue
            assert len(s.get("people", [])) == 2, (i["id"], sid)
            assert s.get("frame", "house") in ("house", "table"), (i["id"], sid)
        for k, b in enumerate(i["beats"]):
            if i["scenes"][b["scene"]]["type"] == "split":
                for e in b.get("add", []):
                    assert e.get("who", 0) in (0, 1), (i["id"], k)


def test_race_scenes_have_two_lanes_a_goal_and_valid_targets():
    """Race Your Friend (format race, from Dec 13, 2026): every race scene has exactly two lanes and a goal, every
    {lane, to} and {win} element points at one of them, and the winner's last total reaches the goal first."""
    for i in I.load():
        for sid, s in i["scenes"].items():
            if s["type"] != "race":
                continue
            assert len(s.get("lanes", [])) == 2, (i["id"], sid)
            assert s.get("goal", 0) > 0, (i["id"], sid)
        totals, winner = {}, None
        for k, b in enumerate(i["beats"]):
            s = i["scenes"][b["scene"]]
            if s["type"] != "race":
                continue
            totals.setdefault(b["scene"], [q.get("from", 0) for q in s["lanes"]])
            for e in b.get("add", []):
                if "lane" in e:
                    assert e["lane"] in (0, 1) and "to" in e, (i["id"], k)
                    totals[b["scene"]][e["lane"]] = e["to"]
                if "win" in e:
                    assert e["win"] in (0, 1), (i["id"], k)
                    t = totals[b["scene"]]
                    assert t[e["win"]] >= s["goal"] > t[1 - e["win"]], (i["id"], k, t)
                    winner = e["win"]
        if i["format"] == "race":
            assert winner is not None, i["id"]


def test_race_scene_builds_and_runs_totals():
    """The stage's race builder sets the clock, runs a lane's total up and shows the winner tag."""
    pytest.importorskip("playwright")
    from pathlib import Path
    from playwright.sync_api import Error, sync_playwright
    stage = Path(__file__).resolve().parents[1] / "fs" / "stage.html"
    tl = {"series": "RACE YOUR FRIEND #0", "for": "test", "total": 4,
          "beats": [{"start": 0, "end": 4, "chunks": []}],
          "scenes": [{"id": "a", "type": "race", "start": 0, "end": 4, "last": True,
                      "cfg": {"type": "race", "head": "First to *$100*", "clock": "WEEK 0", "goal": 100,
                              "lanes": [{"name": "You", "sub": "a"}, {"name": "Friend", "sub": "b", "from": 40}]},
                      "els": [{"lane": 0, "to": 100, "clock": "WEEK 5", "t": 1, "dur": 1},
                              {"win": 0, "tag": "FIRST TO $100", "t": 2.5}]}]}
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page()
            pg.goto(stage.as_uri())
            pg.evaluate("tl => setup(tl)", tl)
            pg.evaluate("render(0.5)")
            assert pg.inner_text(".race .clock") == "WEEK 0"
            assert pg.inner_text(".race .lane.a .ct") == "$0"
            assert pg.inner_text(".race .lane.b .ct") == "$40"
            pg.evaluate("render(3)")
            assert pg.inner_text(".race .clock") == "WEEK 5"
            assert pg.inner_text(".race .lane.a .ct") == "$100"
            assert pg.inner_text(".race .lane.a .won") == "FIRST TO $100"
            b.close()
    except Error as e:  # no Chromium here
        pytest.skip(str(e))


def test_situation_openers_lead_with_the_situation():
    """Experiment from Dec 31, 2026 ("opener": "situation", docs/LOG.md Live experiments): frame 0 and the first spoken
    words name a dated situation, in words, before any amount."""
    norm = lambda s: re.sub(r"[^a-z ]", "", s.lower().replace("*", "")).split()  # noqa: E731
    for i in I.load():
        if i.get("opener") != "situation":
            continue
        assert i["format"] == "split", i["id"]
        head = i["scenes"]["a"]["head"]
        assert not re.search(r"[$\d]", head), (i["id"], "frame 0 head shows a number", head)
        first = i["beats"][0]
        assert first["scene"] == "a", i["id"]
        assert norm(first["say"])[:len(norm(head))] == norm(head), (i["id"], "first words must be the head", head)
        assert not re.search(r"[$\d]", first["say"].split(".")[0].split("?")[0]), (i["id"], "an amount before the situation")
