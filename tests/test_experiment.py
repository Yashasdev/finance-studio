"""fs.experiment joins act-reels history and metrics to items.json tags by id."""
from fs import experiment as X

ITEMS = [{"id": "split-1", "format": "split", "opener": "situation"}, {"id": "split-2", "format": "split"},
         {"id": "race-1", "format": "race", "opener": "situation"}]
HISTORY = [{"date": "2027-01-02", "slot": "18:30", "subject": "split", "fingerprint": "breakdown:id=split-1"},
           {"date": "2027-01-02", "slot": "20:30", "subject": "split", "fingerprint": "breakdown:id=split-2"},
           {"date": "2027-01-02", "slot": "16:30", "subject": "race", "fingerprint": "breakdown:id=race-1"},
           {"date": "2026-12-20", "slot": "20:30", "subject": "split", "fingerprint": "breakdown:id=split-2"}]


def post(date, slot, plat, views, reach, shares=0, saves=0, snap=True):
    return {"date": date, "slot": slot, "platform": plat,
            "snapshots": {"1d": {"views": views, "reach": reach, "shares": shares, "saves": saves}} if snap else {}}


METRICS = {"posts": {"a": post("2027-01-02", "18:30", "instagram", 400, 300, 3, 1),
                     "b": post("2027-01-02", "20:30", "instagram", 200, 200, 0, 2),
                     "c": post("2027-01-02", "16:30", "instagram", 999, 900),          # other format: left out
                     "d": post("2026-12-20", "20:30", "instagram", 50, 40),            # before --since: left out
                     "e": post("2027-01-02", "18:30", "tiktok", 300, 0, snap=False)}}  # no day-1 snapshot yet


def test_rows_tag_by_id_and_skip_other_formats_old_and_unsnapped_posts():
    rs = X.rows(HISTORY, METRICS, ITEMS, "opener", "situation", "split", since="2027-01-01")
    assert sorted((r["group"], r["views"]) for r in rs) == [("rest", 200), ("tagged", 400)]


def test_summary_medians_and_pooled_rates():
    rs = X.rows(HISTORY, METRICS, ITEMS, "opener", "situation", "split", since="2027-01-01")
    s = X.summary(rs)
    assert s[("tagged", "instagram")] == {"n": 1, "views": 400, "shares_per_reach": 0.01, "saves_per_reach": 1 / 300}
    assert s[("rest", "instagram")]["shares_per_reach"] == 0
    assert ("tagged", "tiktok") not in s


def test_zero_reach_gives_no_rate():
    s = X.summary([{"group": "tagged", "platform": "tiktok", "views": 10, "reach": 0, "shares": 0, "saves": 0}])
    assert s[("tagged", "tiktok")]["shares_per_reach"] is None
