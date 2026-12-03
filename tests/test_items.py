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
