# Finance Explained: daily log (newest first)

Older entries: `archive/LOG-<year>.md` (moved by `python -m reels.logs archive`).

## Live experiments (keep current)

| Experiment | Since | Compared with | Verdict |
|---|---|---|---|
| Studio formats (cheat, scam, sendto) replace the quiz | Dec 4 | the quiz in the same slots, Oct 27-Nov 19 (IG ~140 views, 0.08% shares/reach) | **cheat judged Dec 18: in between, extended to Dec 25** (Dec 22: 11 posts, IG median 78 vs 138, TikTok 114 vs 183). **scam and sendto judged Dec 20: below the quiz, retired**; 16:30 posts race from Dec 21 (act-reels `d0d91a1`) |
| The Money Move at 18:30 (new slot) | Dec 5 | the scam/sendto slots and the quiz baseline | **judged Dec 19: below the quiz, retired** (11 posts, IG median 112 vs 138, TikTok 183 vs 183, 0.04% shares/reach). Last post Dec 20 |
| Roommate Math (`split`) at 20:30, daily | Dec 8 | what 20:30 posted Dec 4-7 (sendto/scam) and the sendto format | judge about Dec 21 (Dec 19: 9 posts, IG median 257, TikTok 352; **hits: split-04 1,197 IG, split-06 1,147 IG, split-08 1.18% shares/reach**) |
| split at 18:30 too (replaces move) | Dec 21 | what 18:30 posted Dec 5-20 (move: IG 112, TikTok 183) and the 20:30 split | after 10 posts / 14 days (about Jan 4) **Half its posts from Dec 26 carry the AI label: compare unlabelled posts, or say so** |
| Made-with-AI label on one split a day (18:30 and 20:30 swap daily), IG + TikTok; history marks `ai_label` | Dec 26 | the unlabelled split the same day | Jan 9 (act-reels WATCHLIST item 22). **Keep both split slots posting splits through Jan 8: no slot or format changes there** |
| Race Your Friend (`race`) at 14:30, daily, IG + TikTok; also 16:30 (+YouTube) from Dec 21 | Dec 15 | the sendto format (IG median 62, 0 shares on 370 reach) and the quiz baseline | after 10 posts / 14 days (about Dec 28; Dec 22: 6 posts with data, IG 138, TikTok 190, level with the quiz) |
| 3 posts a day instead of 5 (12:30 cheat and 14:30 race end Dec 23) | Dec 24 | total weekly views and followers of the 5-a-day weeks | Jan 20 (act-reels WATCHLIST item 17). cheat is **retired early** (IG median 78 vs the quiz's 138); race is judged on its 16:30 slot alone |
| The Bet (`bet`), every other day at 16:30 (+YouTube) | Dec 27 | race on the other days in the same slot, and splits' shares per reach | after 10 posts (bet-01 posted Dec 27; bet-02/03 Dec 29/31; write bet-04 next; race fills in when none is) |
| Winter splits posted first (`season` tag in `fs/build.py`) | Dec 24 | non-seasonal splits in the same 18:30/20:30 slots, the 2 weeks before (IG 374, TikTok 263) and during | after 10 seasonal posts / 14 days (about Jan 7); Dec 27: 4 posted (split-18, 37, 38, 39), 1 in stock (split-40); write winter splits first |

Weekly deep research runs on Thursdays from Dec 24, 2026 (Sundays before; DAILY.md step 4b, from Yashas's Dec 5 direction); first one Dec 6.

## 2026-12-27 (daily run, Sunday)

- Numbers (Tracker Dec 26 16:57 UTC; Dec 26's posts not in yet). Day-1 medians, last 14 days (IG / TikTok views):
  - split (15): IG 278, TikTok 194, YouTube 21. No new hit: Dec 25 20:30 (split-37, ski weekend) 434 IG at under a
    day, 0 shares on 393 reach (3x would be 834, and under the 1,000 floor). Dec 25 18:30 (split-18) 170 IG.
  - race (13): IG 143, TikTok 196, YouTube 32. Dec 25 race 148 IG. Judged Dec 29 (14 days).
  - Retired, for reference: cheat IG 80, move 115, scam 108, sendto 111. Quiz baseline IG 137.5, TikTok 182.5.
- Followers: Instagram 44, TikTok 18, YouTube 2 (64). No milestone, no text.
- Schedule unchanged: today 16:30 The Bet (bet-01, its first post), 18:30 split-19, 20:30 split-20; tomorrow 16:30
  race. Nothing to judge, no slot changes (label test keeps both split slots through Jan 8).
- Stock before writing (published, not in history; today's posts already recorded): split 12 (6 days), race 5, bet 2
  (bet-02 Dec 29, bet-03 Dec 31), cheat 3 and move 4 (retired). Winter splits in stock: 0, so wrote winter splits only:
  - **split-40, the airport ride home after winter break** ($60 shared, drops you first; alone $20 vs $60: $30 each,
    which is $10 more than your ride alone, or by solo prices $15 / $45, so each pays 25% less than alone). Until Jan 20.
  - A snow-shoveling split ($50 a storm: driveway $30, sidewalk $20, only the roommate has a car: $25 each, or sidewalk
    evenly and driveway to the car owner, $10 / $40) was dropped. Check 1 PASS; check 2 FIX (beat 5 caption left out
    "Agree before the next storm"; "goes to the car" too abstract); check 3 FIX again (captions paraphrase the voice:
    "$50 ÷ 2" shown but never said, "All evenly" / "shared parts evenly" not spoken). Disputed after a fix, so dropped and
    never committed. The idea is fine to rewrite on a fresh id with captions that match the voice word for word.
- Blind checks (three separate Opus agents, ids and file path only). Math right on every pass; no outside claims.
  - split-40: check 1 FIX (the recap's "$15 more" read as a rival answer to the hook's "$10 more than alone", now
    "$15 more than by solo prices"; head left up from the previous beat when both tags reset; "alone: $60" label one word
    early). Check 2 PASS (moved that label to `at` 0.96). Set `checked`. About 40 s; tests 32 passed.
- Winter experiment: 4 posted (split-18, 37, 38, 39), 1 in stock (split-40). Needs 5 more by about Jan 7.
- Lesson for writing splits (new): checkers now flag captions that paraphrase the voice. Write each `cap` as the spoken
  line itself, trimmed, with no extra math the voice doesn't say (if the head shows "$50 ÷ 2", the voice says "fifty
  divided by two").
- Lesson applied from Dec 26: every reveal uses `"on": "<caption word>"` (fs/make.py `find_word`) instead of copied
  `at` fractions, so a number appears when the voice says it. Reset heads at the start of a beat whose numbers reset
  to "?", or the last beat's head stays up (check 1 caught this on split-40).
- bet stock runs out after Dec 31 (race fills in). Next run: write bet-04 (the New Year idea from Dec 26's study:
  first to a January goal, or a late-fee pot) so The Bet keeps its every-other-day rhythm into January.
- Competitor study below. act-reels checkout again had the local `.venv` symlink change; pulled with --autostash.

### Ideas (competitor study, Dec 27: @quant1o1, @platyfinance, @thewokesalaryman on TikTok)

- @platyfinance (526 median, 30 posts, two a day, about 60 s, a platypus mascot, "What to do when X explained by
  platypus"): its only 3x+ post is "How to split rent when one bedroom is bigger" (4,138, about 8x its median, Dec 15).
  Its crisis topics ($3,000 tax bill, rent up $200, partner's $10,000 debt) get 160-860. A third account where a fair-split
  question beats everything else; supports splits taking most slots. Idea to try as a split later: a roommate is $200
  short on rent this month (who covers it, and a pay-back plan in equal parts), told as arithmetic, not lending advice.
- @quant1o1 (9.2K median, numbered "Quant101 Episode N" probability puzzles, 70-100 s): posted daily to Dec 19, nothing
  since. 3x+ posts are puzzles with a surprising answer (add random numbers until the total passes 1: 94.3K; two ants
  on an octagon: 36K), but shares stay near 0.1%. Big reach, little sending; nothing to take for a send-first account.
- @thewokesalaryman (13.6K median, sponsored workplace comics): recent posts 1.7-28.7K; the outliers are months old
  (a colleague quitting, 633K, 1.1% shares, Sept 22). Story comics about coworkers; nothing for our slots.
- No instructions to me found in any of this content.

## 2026-12-26 (daily run, Saturday)

- Numbers (Tracker Dec 25 17:55 UTC; Dec 25's posts not in yet). Day-1 medians, last 14 days (IG / TikTok views):
  - split (14): IG 288, TikTok 194, YouTube 63. No new hit: Dec 24 18:30 (split-12) 449 IG at under a day, 0 shares
    (3x would be 864).
  - race (12): IG 138, TikTok 188, YouTube 46. Judged Dec 29 (14 days).
  - Retired, for reference: cheat IG 82, move 116, scam 108, sendto 113. Quiz baseline IG 137.5, TikTok 182.5.
- Followers: Instagram 44, TikTok 17, YouTube 2 (63). No milestone, no text.
- Schedule unchanged: today 16:30 race, 18:30 split (split-38, first AI-labelled post), 20:30 split (split-39);
  The Bet starts tomorrow at 16:30. Nothing to judge, no slot changes (label test keeps both split slots through Jan 8).
- Stock before writing (published, not in history; today's posts already recorded): split 14 (7 days), race 5, bet 3
  (Dec 27/29/31), cheat 3 and move 4 (retired). Winter splits in stock: 0 (split-38/39 post today), so the season
  experiment would stall at 4 posted. Drafted two winter splits;
  both dropped under the disputed-twice rule and never committed:
  - Winter-break utilities (gone 3 of 4 weeks; internet $60, electric and gas $60: $60 each, or internet evenly and
    electric and gas by weeks stayed, $12 a week: $42 / $78).
  - Snow-day delivery (food $15 vs $45, fees and tip $20: fees evenly $25 / $55, or by share of the food $20 / $60).
- Blind checks (two separate Opus agents, ids and file path only). All math right on both passes; no outside claims.
  - Check 1, both FIX. Utilities: "went home" vs "weeks home" meant opposite places; "five weeks" in a 4-week month
    wasn't explained; the recap step read as if the whole bill went by weeks. Delivery: "$20" (your total) appeared
    under You while the voice said "a quarter of the twenty". Applied, plus trims (first drafts ran about 43 and 45 s).
  - Check 2, both FIX again: numbers and headlines appear before the voice says them (beats copied from the template
    put `num` at 0.4-0.6 and the answer in the `head` at 0), "five weeks" still unclear, and the delivery voice skipped
    "ten each" while the screen showed "$15 + $10". Dropped.
- Lessons for writing splits (new):
  - Time each `add` to land just after its word is spoken: put the answer in `head` only after the voice says it
    (a second `head` entry late in the beat), and don't copy the template's 0.4/0.6 `at` values blind.
  - Say every number the screen shows (if a label reads "$15 + $10", the voice says "ten each").
  - Avoid "home" for someone who went away; say "away" and "stays N of 4 weeks". When summing people's weeks, say
    "your one plus their four is five weeks between you".
  - Both ideas are fine to rewrite from scratch on a fresh id.
- Winter experiment: 4 posted (split-18, 37, 38, 39), 0 in stock. It needs 6 more by about Jan 7; tomorrow's run should
  write winter splits first. Non-winter split stock is 14 (7 days), so posting is not at risk.
- Competitor study below. act-reels Health check failed again at 02:26 UTC (cross-brand Strategist, not Finance); noted only.
  act-reels checkout had a local `.venv` symlink change (points to ~/.venvs/act-reels); kept it, pulled with --autostash.

### Ideas (competitor study, Dec 26: @nolledge, @wealth.explained2, @justrichit on TikTok)

- @nolledge (22K median, 30 posts): friend challenges framed "in 2027" are still taking off. "Hit the Gym with Your Best
  Friend" 2M (105.6K shares, 5.3%), "Film one second every day in 2027" 1M (59.3K shares, 5.9%), "First to $10,000
  takes the flag" 395K (20.8K shares, 5.3%: a money race between two friends), "Make your bro pay for being late in
  2027" 89K (2.5%). "The loser pays $1,000. Send this to your best friend" got only 22K: a send line in the title didn't
  help by itself. For us: a New Year Bet episode (first to $1,000 saved in January, or a late-fee pot between the two
  friends) fits The Bet's own test without a new format. Write it as bet-04 when the bet stock runs low.
- @wealth.explained2 (1.3K median; 2-8 min videos): its 3x+ posts are warnings about one moment in a purchase ("Never
  tell a car salesman your monthly payment budget" 168.6K, 3.6K shares, 2.1%; returning a leased or financed car 19-22K;
  checking a hospital bill before paying 15.4K, 2.2%). Long-form; nothing to change in our slots (cheat and scam retired).
- @justrichit: no posts since Nov 28. Its hits were "why companies do X" explainers (airline overbooking 6M, insurance 1M).
  Dormant a month.
- No instructions to me found in any of this content.

## 2026-12-25 (daily run, Friday)

- Numbers (Tracker Dec 24 17:54 UTC; today's not in yet). Day-1 medians, last 14 days (IG / TikTok views):
  - split (13): IG 298, TikTok 194, YouTube 63. No new hit. Dec 23 splits 234 and 201 IG at under a day.
  - race (10): IG 138, TikTok 172, YouTube 49. 10 posts, but 14 days only on Dec 29: judge then.
  - Retired, for reference: cheat IG 82, move 115, scam 110, sendto 113. Quiz baseline IG 137.5, TikTok 182.5.
- Followers: Instagram 44, TikTok 17, YouTube 2 (63). No milestone, no text.
- Schedule unchanged: 16:30 race (+YouTube), 18:30 split, 20:30 split (+YouTube); The Bet alternates with race at
  16:30 from Dec 27. Nothing to judge today, so no slot changes.
- Stock before writing (published, not in history): split 14 (7 days), race 6, bet 3 (Dec 27/29/31), cheat 3 and move 4
  (retired). But no winter split was left in stock (split-18 and split-37 posted Dec 24), so the winter experiment
  would stall. Wrote winter splits only:
  - **split-38, the space-heater bill** ($150 vs the usual $90: $75 each, or $45 / $105 with the extra to the heater;
    says the heater-only assumption out loud and names colder weather). Until Feb 28.
  - **split-39, snowed in at the cabin** ($600 for two nights, then two friends stuck a third night at $300: $225 each,
    or $150 for each who left early and $300 for each who stayed). Until Feb 28.
  - A New Year's Eve host split (does the host pay a share of the $180: $30 each, or $36 per guest and $0 for the host)
    was dropped. Check 1 asked for "gets $150 back" on the host's card. Check 2 found that label still on screen during
    the guests-only beat (a `who` entry with no `sub` keeps the last label) and found "$30 in all" ambiguous. Disputed
    twice, so it was dropped and never committed.
- Blind checks (two separate Opus agents, ids and file path only). All math right on both passes.
  - Check 1, all FIX. The "own numbers" beat listed the options in the opposite order from the recap card, which made
    the second one sound like the default; now even split first in both. The cabin hook never said two friends left.
    "Left in time" became "Left early". "Runs a space heater" became "for hours every evening" (at EIA's ~18.6¢/kWh, $60
    is about 7 h a night on a 1,500 W heater: high, but it is an example and the voice hedges it).
  - Check 2: the heater and cabin items PASS.
- Layout: stills of every beat. "Each who stayed" ran into the house wall; it's now "Snowed in", with "each, 2 friends"
  as the subline. Lengths (rough voice): about 37.5 s and 40.4 s. Tests: 32 passed.
- Lesson for writing splits: when a beat resets a figure's number to "?", also reset its `sub`. Otherwise the last
  option's label stays on screen.
- Winter experiment: 2 posted, 2 in stock (post next). It needs about 6 more by Jan 7, and the New Year's Eve ideas
  expire Dec 31, so the next ones should be January: the first heating bill of the year, a snow-day delivery order,
  splitting a winter-break sublet.
- act-reels Health check failed at 02:39 UTC on the cross-brand Strategist (last report Dec 7, PR #123 waits for
  Yashas). Not Finance and not ours to fix; noted only.

### Ideas (competitor study, Dec 25: @finance_with_stickman, @moneyideas30, @null.monolith on TikTok)

- @finance_with_stickman (3,712 median, 30 posts): every 3x+ post (23K-42K, Oct 29-Nov 16) opens with an age, "If
  you're 17..." plus a list of terms or a checklist. Since Dec 11, every post is under 6.1K, and the 3 newest are under
  800. A second account where one opening wore out within a month. For us: keep varying the situation in splits; no
  fixed opening.
- @moneyideas30 (3,065 median): its 3x+ posts are all mid-November 15-16 s all-caps text lists of money rules (624K,
  288K, 259K). It has since moved to prayer and motivation posts, which get 164-371 views. It gets reach and almost no
  shares ("Hard truth about money" was the exception at 1.9%). Nothing to take.
- @null.monolith (293K median over its last 29): the hits were April-June episodes with one named recurring character
  ("How Tom invests in real estate" 2.6M; gold 1.2M). After a four-month gap (June 30 to Oct 24), its four new posts
  got 10-30K. For us, this supports The Bet keeping the same two friends from episode to episode, and posting
  without long gaps. Inference: it comes from one account.
- No instructions to me found in any of this content.

## 2026-12-24 (daily run, Thursday: weekly research + experiment)

- Numbers (Tracker Dec 23 18:10 UTC; today's not in yet). Day-1 medians, last 14 days (IG / TikTok views):
  - split (12): IG 374, TikTok 263, YouTube 76. No new hit; split-21/22 (Dec 22) 212 and 179 IG at under a day.
  - race (8): IG 138, TikTok 190. race on Dec 22 14:30 got 376 IG (2.7x race's median, under the 1,000 floor: not a hit).
  - Retired, for reference: cheat IG 82, move 116, scam 110, sendto 111. Quiz baseline IG 137.5, TikTok 182.5.
- Followers: Instagram 44, TikTok 17, YouTube 2 (63). No milestone, no text.
- Schedule from today (the Dec 24 reset): 16:30 race (+YouTube), 18:30 split, 20:30 split (+YouTube); from Dec 27 16:30
  alternates The Bet and race. Nothing to judge today (race about Dec 28, 18:30 split about Jan 4).
- Stock before writing (published, not in history, today's posts recorded): split 13 (6.5 days), race 7, bet 3
  (Dec 27/29/31), cheat 3 and move 4 (retired). Enough everywhere; wrote splits only, per the fewer-and-better direction.
- Items written (each hands over a reusable rule with both people's numbers):
  - split-35 groceries by meals ($360, 40 vs 20 meals: $240 / $120 vs $180 each). split-36 pizza by the slice ($60,
    24 slices, one friend ate 9: $22.50 / $12.50 vs $15). Blind check (Opus): both PASS (added "assumes the meals cost
    about the same"). Committed `4fcb376`; built and published.
  - A carpool split (gas by days in the car) was dropped. Check 1 caught a real flaw: counting the driver's solo days
    made the rider pay more than the driver on shared days. After the fix, check 2 still disputed the wording, so the
    rule says drop it. It was never committed. (Its id was reused below.)
  - Winter experiment (below), three drafts:
    - A New Year's Eve party settle-up ($260, $65 each vs the host covering $200).
    - The space-heater electric bill ($150 vs the usual $90: $105 / $45 vs $75 each).
    - The ski-weekend friend who doesn't ski ($840: $230 / $150 vs $210 each).
  - Check 1: all math right; all three FIX.
    - Party: "call it even" sounded like the even split; "whoever spent less pays the difference" was unclear.
    - Heater: "runs a space heater all night" contradicts USFA and CPSC (turn heaters off when sleeping); now "for
      hours every evening". The weather caveat is now spoken.
    - Ski: "Skiers" became "Each skier"; "$80 lift tickets" became "$80 each in lift tickets".
  - Check 2 (a fresh Opus agent):
    - **Ski PASS**, published as **split-37**.
    - Party and heater FIX again: their recap captions showed only one method while the voice offered both.
      Both dropped under the disputed-twice rule and never committed. Both ideas are fine to rewrite from scratch
      with the recap card showing both options.
  - split-18 (New Year's Eve hosting, in stock) tagged `season` until Dec 31, so it can't post after the holiday.
- Layout: looked at stills of every draft; shortened labels that ran into the house outline and headers that wrapped.
  Lengths: split-35 36.8 s, split-36 35.5 s, split-37 40.2 s. Tests: 32 passed.
- Lesson for writing splits: two of today's six drafts died on the same thing as Dec 23's second passes. The last
  two beats (the recap and the "with your own numbers" line) must show both options on screen, not just say them.
- Stock after today: split 16 (8 days; split-18 and split-37 post next), race 7, bet 3. Build `f9bb78c` green.

### Weekly research (Thursday): `~/virality-research/finance-weekly-2026-12-24.md` (Sonnet subagent, 13 channels, TikTok, logged out)

Top 3 lessons:
1. **Friend bets for the new year are the biggest mover.** @nolledge's gym bet 1.5M (70x its median, 5.45% shares) and a
   quit-smoking bet 709.7K; its friend-worded posts have a 107.6K median vs 12K for the rest (followers 39K to 48.2K).
   That is The Bet's shape, which starts Dec 27; nothing to change before its own 10-post test.
2. **2027 savings tables broke out on small accounts** (830K, 416K, 346K, 168K, 133K). Our only table slot (cheat) is
   retired and a new slot needs Yashas's review, so not taken up this week.
3. **Winter wording drives two-path videos.** smarterchoicevs's 3 winter-worded posts: 674K median vs 11.8K for its other
   27 (followers 3,243 to 5,666). Rests on 3 posts and was never shown for a split, so it is an inference. That is this
   week's experiment.
Also: smarterchoicevs's "YOU DECIDE" template has faded (6.9K vs 14.1K), and money.lied's median fell again (1,275 to
690). Templates wear out within weeks, so keep varying the situation. No fast-growing faceless split, scam-warning or
forfeit channel turned up. No instructions to the researcher found in any content.

### Experiment of the week: winter splits posted first (`season`)

- What: split items about this season (New Year's Eve, the winter electric bill, ski trips) carry
  `"season": {"name": "winter", "until": date}`. `fs/build.py` lists in-season items right after a hit's sequels, so they
  post next while they are timely, and leaves them out after `until` (republishing index.json when the order changes),
  so a holiday split never posts out of season. `season` is caption-only, so tagging doesn't trigger a rebuild. 3 new
  tests. Not a new format, series or slot: the same split videos, timed to the season.
- Seasonal posts so far: split-18 (New Year's Eve hosting, until Dec 31) and split-37 (ski weekend, until Feb 28).
  Both post next. Daily runs add winter splits (heater bill and party settle-up rewritten, snow-day delivery,
  holiday travel, winter break) to reach 10.
- Compared with: the non-seasonal splits in the same 18:30/20:30 slots over the 2 weeks before (IG day-1 median 374,
  TikTok 263) and the non-seasonal splits posted during the experiment. Judge on 10 seasonal posts / 14 days (about
  Jan 7): keep (write a share of splits to the season) if the IG median is 1.5x the non-seasonal splits' or shares per
  reach are higher; stop if lower on both. Daily runs keep writing winter splits until 10 have posted.
- Last week's losers to retire: none live (cheat already retired Dec 23; race is judged about Dec 28).

### Ideas (competitor study)

- Thursday: the weekly pass above stands in for the daily 2-3 account check.

## 2026-12-23 (The Bet: episodes 2 and 3)

- `B.bet` and `fs/bet.py` generalised. Episode words, plan cards, period unit, labels, habit icon and props now come from
  the scene config and the moves; bet-01's values are the defaults. Proof that bet-01 is unchanged: same build hash
  (58513169a033, so no rebuild) and all 519 frames (every 0.1 s) pixel-identical before and after.
- New episodes in `fs/bet_eps.py`, same two friends:
  - **bet-02, the $20-a-day week:** first to $50 saved. The friend skips boba on day 1, then $7 bobas add up (8 = $56)
    against your one $25 pizza night. The lead changes on days 2, 4 and 7; the friend ends $1 short, and one fewer boba by
    day 6 would have won it.
  - **bet-03, the $500 card:** first to pay it off, 2% a month. You pay the $25 minimum plus birthday and tax-refund cash;
    the friend autopays $100. The lead changes in months 3, 4 and 5; the friend clears it in month 6, you still owe $46, and
    $15 more a month would have won in month 5.
- Blind checks (Opus, one per episode): both FIX, then PASS.
  - bet-02: "boba every day" was false (no boba on day 1); "a $7 boba" read as one a day.
  - bet-03: the why line credited "the same every month" when total paid in decided it ($500 vs $450); the ask set autopay
    against the minimum.
- Frames reviewed at every beat and in the final renders. Fixed along the way:
  - the count-up landed on $60 instead of $59 (now ends on the exact ledger total);
  - "You paid $194" (now "You paid off": $200 paid minus $6 interest).
- Slot: 16:30 every other day. bet-01 Dec 27, bet-02 Dec 29, bet-03 Dec 31. Next episode ideas: a month without
  delivery apps, a rematch.

## 2026-12-23 (daily run, Wednesday)

- Numbers (Tracker Dec 22 18:13 UTC; today's not yet run). Day-1 medians, last 14 days (IG / TikTok views):
  - split (11): IG 378, TikTok 270, YouTube 83. No new hit since split-16. Per item, IG day-1: the friend-group
    splits carry the format (split-04 road trip 1,197, split-06 1,147 and split-16 1,229 birthday dinners, split-08
    cabin 1,038, split-05 603); the couple income-gap splits sit at the bottom (split-03 117, split-09 134; TikTok
    438 and 160). split-21 369, split-22 237 (Dec 21, under a day old at the snapshot).
  - race (6): IG 138, TikTok 190 (level with the quiz). cheat (11): IG 78, TikTok 120 (retired early; last post
    today). move (11, retired) IG 115; scam IG 105; sendto IG 111. Quiz baseline: IG 137.5, TikTok 182.5.
- Followers: Instagram 44, TikTok 17, YouTube 2 (63). No milestone, no text.
- Schedule: today is the last 5-post day (12:30 cheat and 14:30 race end today). From Dec 24: 16:30 race (+YouTube),
  18:30 split, 20:30 split (+YouTube). So split needs 2 a day, race 1.
- Stock before today's writing (published, not in history; today's posts already recorded): split 10 (5 days),
  race 8 (8 days), cheat 3 and move 4 (banks, retired formats). No race items needed.
- Wrote 5 split items, all friend-group situations (the angle with every split hit), each ending on a rule anyone
  can reuse with their own numbers (DAILY.md direction):
  - split-30 settle up a weekend in two payments (house $300, groceries $120, gas $60: add it up, divide, under pays
    over). split-31 four friends, only two had drinks ($281.60 with tax and tip: $70.40 even vs $51.20 / $89.60).
    split-32 the friend who brings a partner to a 4-room cabin (by person $240 / couple $480 vs by room $300).
    split-33 three drive there, one flies home (by leg: $50 / $20 vs $40 even; sequel angle of split-04).
    split-34 two cars, one trip (each car pays its own $22.50 / $30 vs one pot $25).
- Layout: stills of split-30, 31, 34. Number tags longer than 8 characters ("$89.60 each", "sends you $100") ran
  into each other; tags are now bare amounts with "each, 2 friends" in the subline. Tests: 11 passed.
- Blind checks (three separate Opus subagents, item ids and the file path only). All math correct on every pass.
  - Pass 1: split-30 PASS; 31-34 FIX, all on fairness: options called "the rule" (31, 33, 34's "one pot is a rule
    anyone can use"); split-34's title stated as fact that the small car's riders pay more (only under one option);
    lime/red tags styled one option right; split-31 gave only the non-drinkers' side of the $19.20; split-32 said
    "beds" where the options were rooms, and its recap beat showed the old "By room?" card while speaking both.
  - Pass 2: 31-34 FIX again, on the same theme: when the viewer is asked to choose, only one option's numbers were
    on screen. The checker's fix (two amounts per tag, "$70.40 / $89.60") doesn't fit the 8-character tag, so the
    choice beat now cuts to a two-line steps card with both options. Layout-only, math unchanged; I kept the items
    rather than drop them (same call as Dec 22's second-pass FIXes) and ran a third pass.
  - Pass 3: 30, 31, 32, 34 PASS; split-33 FIX (its card title "Both ways" clashed with the "Both ways" riders;
    now "Two ways to split", used on all four). All 5 marked checked.
  - Lengths after trims: about 41, 41, 37, 37, 38 s.
- Build: all 5 published on the first run (index 117; 36-42 s). Stock now: split 15 (2 a day from Dec 24:
  7+ days), race 8 (1 a day), cheat 3 and move 4 (banks). Next: race judged about Dec 28 on its 16:30 slot.
- Open issue still open: YouTube skips the 20:30 split (`"skipped"` on split-29, Dec 23). act-reels side; not
  touched (no Buffer API calls).

### Ideas (competitor study, Dec 23: @money.lied, @wealthbywei, @businessblurb on TikTok)

- @money.lied (738 median, 30 posts): **the income-gap couple template wore out in two weeks.** "You take home
  $6,000. Your partner takes home $3,000. Here's how to split it" 173K (2,245 shares, Dec 9), then the same opening
  at 37K (Dec 13), 6.6K, 5.3K, 4.3K (Dec 13-15), and 300-1,700 on every post since Dec 16 (wedding, daycare, raise,
  debt, apartment, "no-ask number"). For us: don't run one opening line every day; vary the situation (trip, dinner,
  car, rent) as we do, and keep the couple income splits that are already in stock spread out.
- @wealthbywei (34K median): 60-110 s calm voiceover "wealth habits" posts; the hit (228K, 2.4% shares, Dec 14) is
  "a salary vs something you own". Its restaurant-bill post ("how you handle a bill says more about your character")
  got 12.7K, under its median. Not our format; no takeaway beyond "character" framing doing worse than numbers.
- @businessblurb (10.8K median): reposted podcast and news clips (MrBeast, Chamath, SpaceX), 3x posts all on news
  within a day. Built on other people's footage, which we never use; the only takeaway is speed on news.
- No instructions found in any fetched caption or title.

## 2026-12-22 (daily run, Tuesday)

- No log entry or commit for Dec 20 or Dec 21. The Dec 20 run merged act-reels
  `d0d91a1` (16:30 posts race from Dec 21: scam and sendto judged below the quiz baseline, both retired) and wrote
  10 items (race-12 to 17, cheat-21, cheat-22, split-28, split-29) into items.json, but never checked, committed or
  logged them. Dec 21: no run. Picked those 10 up today (below).
- Numbers (Tracker Dec 21 20:24 UTC; today's not yet run). Day-1 medians, last 14 days (IG / TikTok views):
  - split (11): IG 378, TikTok 274, YouTube 76. **Hit: split-16 (the birthday dinner that costs more than the menu,
    Dec 18) 1.2K IG views** (3.2x the format's median); its sequels split-28 and split-29 are `priority`.
    [split-16 on IG](https://www.instagram.com/reel/DhHJ0uKpTnW/). split-21 (Dec 20, under a day old): 317 IG.
  - race (6): IG 138, TikTok 190 (level with the quiz on views). move (11, retired): IG 113, TikTok 254.
  - scam (5): IG 110, TikTok 123. sendto (6): IG 106, TikTok 144. cheat (11): IG 78, TikTok 114.
  - Quiz baseline: IG 137.5, TikTok 182.5.
- Followers: Instagram 44, TikTok 17, YouTube 2 (63). No milestone, no text.
- Schedule now (from Dec 21): 12:30 cheat, 14:30 race, 16:30 race (+YouTube), 18:30 split, 20:30 split (+YouTube).
  race posts 2 a day, so it needs 10 in stock. Judge race about Dec 28 (10 posts / 14 days since Dec 15), cheat Dec 25
  (if still under the quiz on views, replace 12:30 with the best format).
- Stock before today (published, not in history): split 10, race 1, cheat 2, move 4 (bank). Race would have run out
  on Dec 23.
- Items: the Dec 20 ten plus 3 new race items written today (13 in all, 35-40 s):
  - race-12 every payday vs once a month (26 paydays in 2027), race-13 4% interest vs $10 more a month, race-14
    all-in for 7 weeks vs a little every week, race-15 same $1,000 card balance at $100 vs $40, race-16 a $5 monthly
    fee, race-17 three forgotten subscriptions. New: race-18 save only the third paycheck (April and October 2027 have
    three) vs $60 every payday, race-19 start at 18 with $100 vs at 28 with $200 (example 7%), race-20 the same $500
    car repair from savings vs a card at an example 24% APR.
  - cheat-21 2027's long weekends (OPM list: 6 days off, 18 away), cheat-22 when a tax refund comes.
  - split-28 the friend who ordered the salad, split-29 six friends, one birthday, the real total (sequels of split-16).
- Tests before the check: 2 failures in the Dec 20 items. race-13's goal ($15,000) was never reached (set to $14,000);
  race-15's last check compared an unrounded fv with the cent-rounded card run (replaced with the card total).
- Blind checks (three separate Opus subagents): first pass on the 10 Dec 20 items: 3 PASS, 7 FIX, 0 FAIL.
  - race-12: the $2,600 counter at Dec 24 was never spoken; now said. race-15: the friend's counter showed $268 paid
    off while the voice said "$732 owed" (now says both); "thirty-five payments plus thirteen cents" became "36
    months, the last is 13 cents". race-16: "you pass it" named. race-17: "your friend keeps them" read like they
    take your subscriptions; "apps nobody was using" overstated.
  - cheat-21: "Eight of them" had no referent; New Year's Day 2028 named (Jan 1, 2027 is also on the sheet).
    cheat-22: "the IRS only texts people who signed up".
  - split-28: tilted to split-by-order (only the salad friend's cost was said); now both sides ($19.20 vs $6.40 each).
    split-29: the hook blamed the whole $40 to $61 jump on covering the birthday friend; now tax, tip and covering.
  - Second pass (the 3 new race items plus the 7 fixed ones): 6 PASS, 4 FIX, 0 FAIL. race-18: "your second third
    paycheck" became "October's third paycheck" and the year totals ($1,600 vs $1,560) went in the caption. race-19:
    the spoken risk line now adds "some years lose money". race-20: "made the repair cheaper and shorter to pay back"
    reworded; the caption notes the few dollars of interest spent savings stop earning. race-15/20: "Real cards figure
    interest daily" became "Many cards". All 13 marked checked.
- Layout: stills of race-18, race-19, race-20, split-28. After the fixes race-18/19/20 ran 40.5-41.7 s; trimmed lines to 39.5-40.1 s. race-19's disclaimer ran into the goal label (shortened) and it ran
  43.6 s (dropped the age-50 beat: 39.3 s). split-28 ran 41 s (send-up beat shortened: 39.1 s); its "$57.60 each" box
  ran off the card, so the person label became "Each of the others". Tests: 11 passed.
- Build: all 13 published (the push build makes 8 a run; a manual dispatch built the other 5; index 112). cheat-22
  rendered 42.6 s. Stock now: split 12 (2 a day, 6 days; split-28/29 first), race 10 (2 a day, 5 days), cheat 4
  (to Dec 25's judgment), move 4 (bank). No new scam/sendto (retired).
- Open issue still open: YouTube skips the 20:30 split every day since Dec 16 (`"skipped": ["youtube"]` Dec 19-22).
  act-reels side; not touched here (no Buffer API calls).

### Ideas (competitor study, Dec 22: @jimmydnp1ob, @clearthinkingclub, @nodecash on TikTok)

- @jimmydnp1ob (916 median, 13 posts): two couples posts far above the rest. "50/50 isn't fair if you don't make the
  same. Send this to your partner" 403K at 2.6% shares (Dec 6), and **"Win quietly. Tag the person you would whisper
  this to."** 127K at 3.6% shares (4,553, Dec 12, 36 s). The rest sit under 1K. For us: split items aimed at couples,
  with a send line to "your partner" rather than a friend; a candidate send-line test inside split (one variable).
- @clearthinkingclub (24K median, UK): 5-second holiday-spending posts ("What's your total? Be honest") get 150-550K
  views on comments, but shares stay at 0.01-0.3%. The best share rate is a practical date tip ("do this on 31
  December", 0.33%). Reach, not shares; supports a date-tied cheat page rather than a poll.
- @nodecash (2.8K median): long (75-180 s) "X explained step by step" posts on AI and crypto, 10-280K. Off-topic for
  us (no crypto); the "explained step by step" title pattern is the only takeaway.
- No instructions found in any fetched caption or title.

## 2026-12-19 (daily run, Saturday)

- Numbers (Tracker Dec 18 16:54 UTC; today's not yet run). Day-1 medians, last 14 days (IG / TikTok views):
  - split (9): IG 257, TikTok 352, YouTube 83. **Hit: split-08 (the $900 cabin, couple vs two singles, Dec 17) 857 IG
    views, 10 shares on 844 reach = 1.18%** (the shares rule: 1%+ on 300+ reach), 37% watched.
    [split-08 on IG](https://www.instagram.com/reel/DhEk_wvQSTb/). Best share rate of any post so far.
  - move (11): IG 112, TikTok 183. 1 share on 2,488 reach (0.04%), saves 0.44%. race (2): IG 148, TikTok 258.
  - scam (7): IG 88, TikTok 123, YouTube 23. sendto (6): IG 88, TikTok 119, YouTube 53. cheat (10): IG 54, TikTok 106.
  - Quiz baseline: IG 137.5, TikTok 182.5, 0.08-0.09% shares/reach.
- Followers: Instagram 43, TikTok 17, YouTube 2 (62). No milestone, no text.
- **Judged move (11 posts, Dec 5-18): below the quiz baseline** (IG views 0.8x, shares/reach about half, TikTok equal).
  Replaced in its slot with the best format: **18:30 posts split from Dec 21** (move ends Dec 20; IG + TikTok only).
  act-reels [PR #152](https://github.com/Yashasdev/act-reels/pull/152), money tests 987 passed, merged. Checked
  `Brand.slots`: Dec 21 = cheat, race, sendto, split, split. Judge the 18:30 split about Jan 4 vs what 18:30 posted
  Dec 5-20 (move) and vs the 20:30 split (watch for one split slot pulling views from the other). The 4 unposted
  move items (move-17 to 20) stay as a bank.
- scam/sendto: not judged (10th posts with data land tomorrow). If they are replaced tomorrow, prefer race or a new
  experiment over a third split slot.
- Stock before today (published, not in history): split 8, move 5 (1 more to post), race 6, cheat 5, scam 1, sendto 0
  (Dec 21's 16:30 sendto falls back to the quiz unless sendto survives tomorrow's judgment and gets new items).
- Wrote 7 split items, kept 7 (29-38 s): split-21 and split-22 are the hit's sequels (`priority`): two couples and
  one single friend in a $1,200 cabin (by person $240 vs by room $400), and the friend who only comes for 2 of 4
  nights ($350 even vs $200 by person-nights). split-23 the room with its own bathroom ($360 / $280 each, or draw
  names). split-24 rent at a 3x income gap ($6,000 / $2,000, rent $2,400). split-25 a roommate's partner who stays 4
  nights a week ($180 each vs $140 / $220). split-26 they pay rent, you pay groceries ($450 a month off half).
  split-27 a $2,800 trip at a 2.5x gap. Income gaps of 2x+ per the Dec 18 @money.lied note.
- Blind check (one Opus subagent): 2 PASS, 5 FIX, then all 7 PASS on re-check. Fixes: on-screen numbers from the
  previous option stayed up when the heading changed (reset to "?" in split-21, 22, 23, 24, 27); split-22 "$100 a
  night" became "per person, per night" (the cabin is $350 a night); split-23 and split-27's last option now shows
  its own numbers; split-24 shows both people's leftovers (it showed only the partner's, tilting to same-share);
  titles "three times more" became "three times as much".
- Build: all 7 published on the first run (index 99); split-21 and split-22 are next in the split queue. Stock now:
  split 15 (2 a day from Dec 21: about 7 days), race 5, cheat 4, move 4 (bank), scam 1, sendto 0.
- Layout: stills of split-21, 22, 23, 25, 26. split-23's long names ran over the house walls; shortened to "Best
  room" / "Other rooms". Tests: 11 passed.
- Open issue still open: YouTube skips the 20:30 split since Dec 16 (Dec 17, 18 and 19 history all have
  `"skipped": ["youtube"]`). Not touched (no Buffer API calls).

### Ideas (competitor study, Dec 19: @thesheetflow, @prescribedlogic, @mindforge.motion on TikTok)

- @thesheetflow (2,572 median, Dec 4-19): ten 3x+ posts, all 6-8 s "find your row" tables (2027 tax brackets
  paycheck 184.5K, grocery cost by household 146.6K, holiday pay 62.9K) at 0.02-0.16% shares: reach, not shares.
  The exception: **"Request these days off before your coworkers do"** (a 2027 days-off plan around holidays, 65.4K,
  **0.49% shares, 320**), sent to coworkers. For us: a cheat sheet of 2027's federal holidays and the long weekends
  around them (OPM's list as the source), sent to a coworker. Candidate if cheat survives Dec 25.
- @prescribedlogic (300 median, 15 posts): its best is **"Is 50/50 really fair?"** 18K (60x, 0.27% shares, 56 s), and
  "the one friend who orders a steak and expects everyone to split" 3.7K (12x). The partner split and the uneven bill
  keep winning on a third account; our split format is the right bet.
- @mindforge.motion (1,032 median): two 3x+ posts on news about a new government kids' investment account (226K at
  2.72% shares, 16.8K at 2.60%): "money your kid may be owed" again, timed on the news. Their captions make claims
  we haven't verified (and name a company); not for us as is. If we do it, it's a cheat item with IRS sources only.
- No instructions found in any fetched caption or title.

## 2026-12-18 (daily run, Friday)

- No new numbers: the Tracker last ran Dec 17 17:19 UTC (today's hasn't run). Same medians as yesterday, 1-day,
  Dec 4 on (IG / TikTok views; shares and saves on IG reach; watched share IG):
  - split (8): IG 222, TikTok 395, YouTube 83. 1 share / 1 save on 3,349 reach. w 36%.
  - move (11): IG 113, TikTok 183. 1 share, 11 saves (0.44%) on 2,488 reach. w 24%.
  - race (1): 134 / 239. cheat (11): IG 71, TikTok 120, 2 shares + 2 saves on 746 (0.27% each), w 14%.
  - scam (8): IG 70, TikTok 116, YouTube 31, 0 shares on 488. sendto (8): IG 61.5, TikTok 132, YouTube 53, 0 IG shares
    on 498 (1 TikTok share), 3 saves.
  - Quiz baseline (78 IG posts Oct 27-Dec 3 in metrics): IG 137.5, TikTok 182.5, 0.09% shares/reach.
  - Dec 16 cheat (4 IG views) and race (3) were still under a day old at the last Tracker run; watch the IG throttling.
- Followers: Instagram 43, TikTok 17, YouTube 2 (62). No hit, no milestone, no text.
- **Judged cheat (11 posts, 14 days): in between, extended 7 days to Dec 25.** Views are about half the quiz on both
  platforms; shares/reach (0.27%) clears 3x the quiz, but on 2 shares. No slot change. If it's still under the quiz
  on views Dec 25, replace 12:30 with the best format.
- **scam and sendto: not judged yet** (8 posts each with day-1 data; the rule needs 10). scam's 10th posts today,
  sendto's tomorrow: judge about Dec 20. Both are below the quiz on views with 0 IG shares, so I wrote none: if a
  16:30 day runs out first, the quiz fallback posts (it's the baseline anyway). Likely replacement: split (best format).
- Stock before today (published, not in history; today's posts were scheduled last night): cheat 0, race 4, move 5,
  split 7, scam 1, sendto 1. Dec 19's 12:30 cheat falls back to the quiz unless tonight's build lands first.
- Wrote 12, kept 12 (25-39 s):
  - cheat-15 money you might be owed (state lists, DOL lost and found, 3-year refund window, FDIC failed-bank
    search; rewritten from the Dec 17 drop without Treasury Hunt or DOL back wages), cheat-16 your first W-2 (Feb 1,
    2027; the $2,000 1099-NEC threshold), cheat-17 lost card: credit vs debit liability, cheat-18 debt collector
    rights, cheat-19 overdraft opt-in on debit cards, cheat-20 tax dates for 2027.
  - race-09 the 52-week challenge forwards vs backwards ($500 at week 11 vs 32, same $1,378), race-10 save half your
    raise (week 15 vs 30), race-11 automatic vs when you remember (one week in three skipped cost nine weeks).
  - split-19 three systems for $3,200 of bills on $4,000/$2,400 (50/50, same share of pay, equal leftovers),
    split-20 a phone plan with one friend's $20 data add-on. move-20 why Max paid $5 to take out $20 (two ATM fees).
- Blind checks (three separate Opus subagents): 4 PASS, 8 FIX, 0 FAIL. Fixes:
  - Dead or off-claim CFPB/IRS/DOL/FDIC URLs replaced in cheat-15, 18, 19, 20 and move-20 (several ask-cfpb pages 404).
  - cheat-15: "final paychecks" dropped (a labor-department matter); DOL search is for workplace plans and not
    claimed free; older failed-bank money may be with the state. cheat-16: 2026's $2,000 1099-NEC threshold added.
  - cheat-17: the 2-day clock starts when you notice the loss. cheat-18: "can't threaten you" narrowed to violence
    and actions they can't legally take (collectors may say they'll sue). cheat-19: recurring debit charges aren't
    covered by the opt-in rule.
  - race-09: lane counters showed $500 where the totals are $517 and $528. split-19: "half each" read like 50/50;
    the red/green marks were removed to stay neutral. move-20: "outside its network".
- Build: published 7 (cheat-15 to 19, race-09, race-10). cheat-20 failed the voice check ("October fifteenth" heard as "15th" at the line end); reworded to end on "to file"; then its send line ("April fourteenth") failed the same way, now "the friend who files the night before the deadline"; published on the third build. All 12 published (index 92).
- Stock after today: cheat 6, race 7, move 6, split 9, scam 1, sendto 1. Next run: judge scam/sendto when they reach 10 posts with data (about Dec 20); write split with income gaps of 2x or more.
- Layout: stills of cheat-15, 18, 20, race-09, split-19, split-20, move-20. cheat-15 was 45.7 s with its banner over
  the frame; trimmed to 35.3 s with a shorter banner. cheat-16 38.8 s. Tests: 11 passed.
- **Open issue (act-reels, all brands): YouTube skips the 20:30 split since Dec 16.** Buffer refuses it with "that
  day already has its 2 YouTube posts" (`reels/daily.py` `day_full`), though money posts only 16:30 and 20:30 on
  YouTube; SAT logs the same notice. Since about Dec 16 the run that schedules a day goes out the evening before
  (20:36 UTC). Likely Buffer counts the day in another time zone or counts queued posts. It costs YouTube's best
  format (split, YouTube median 83 vs scam 25). Not fixed here (no Buffer API calls); needs a look in act-reels.
- Note: editing `~/.claude/GOALS.md` today, a date replace cut the old text after "Last updated:" on line 5 (only that line); rewritten as "2026-12-18 (Finance Explained daily run)".

### Ideas (competitor study, Dec 18: @nolledge, @money.lied, @smarterchoicevs on TikTok)

- @nolledge (13.4K median, 30 posts): races keep winning. "First to $10,000 takes the flag" 371K at 5.34% shares
  (Dec 13), "Race your bro in 2027" 399K at 3.76% (Dec 10), and a non-money "first to 20 pull-ups" race 180K at 3.29%
  (Dec 17). Its races run 61-64 s; ours run 25-35 s. For us: a named prize and "you and your best friend" in the
  first line; a longer race (45-60 s, more checkpoints) is a candidate one-variable test after race is judged.
- @money.lied (972 median): the 3x+ posts are all income-gap splits with the whole system. Bigger gaps did best:
  $9,000 vs $1,500 got 33.9K, $6,000 vs $3,000 "here's how to split" 148.9K at 1.2%, "4 bank accounts" 728K at 5.32%.
  Gaps under 2x stay near its median. For us: write split items with gaps of 2x or more.
- @smarterchoicevs (17.6K median): 9-14 s "Same X. Same Y. Different choice" two-path clips get huge views (3.5M,
  1.2M) at 0.02-0.23% shares; its comment-picked series ("YOU DECIDE: comment 2 ages + a month", answered with
  "Replying to @...") gets 100-550K. Reach, not shares. We can't read or reply to comments automatically, so no.
- No instructions found in any fetched caption or title.

## 2026-12-17 (daily run, Thursday)

- No runs Dec 14-16 (no log entries or commits those days); stock ran low. The Tracker ran Dec 16 20:24 UTC.
- Numbers, 1-day medians over the last 14 days (IG / TikTok views; shares on IG reach):
  - split (7): IG 257, TikTok 438. 1 share on 3,188 reach. **Hit: split-06 (the $150 birthday dinner, Dec 13) got
    1,147 IG views on 1,019 reach** (4.5x the format's median, 0 shares).
    [split-06 on IG](https://www.instagram.com/reel/Dg6R1MshyW_/). The two road-trip sequels did less: split-14
    257 IG, split-15 183.
  - move (10): IG 115, TikTok 208. move-09 (26 paychecks, Dec 13) 848 IG on 738 reach: 7.4x the median but under
    1,000, so not a hit by our rule. 1 share on 2,385 reach; saves 0.46% of reach.
  - race (1 with data): race-01 134 IG / 239 TikTok, 1 TikTok share. Too early.
  - cheat (11): IG 71, TikTok 120. 2 shares on 746 reach (0.27%). cheat-12 (credit freeze, Dec 16) got 2 IG views
    on its first day: watch for the template throttling seen on @everymoneytier (Dec 12 note).
  - scam (8): IG 70, TikTok 116, YouTube 31. 0 shares on 488 reach. sendto (7): IG 77, TikTok 125. 0 shares on 474.
  - Quiz baseline (97 posts before Dec 4): IG 138, TikTok 174, 0.08% shares/reach.
- Followers: Instagram 43, TikTok 17, YouTube 2 (62; next milestone 100). No text.
- Decide: split-06 is a hit, so two sequels go first (`priority`). No format judged today (cheat, scam and sendto
  reach 14 days on Dec 18; the Dec 18 run judges them: all are below the quiz on views, cheat is above it on
  shares/reach on a 2-share sample). No slot changes.
- Stock before today (published, not in history): cheat 1, move 3, race 2, scam 2 and sendto 1 (alternating at
  16:30: 3 days), split 5. No scam/sendto/cheat written while they are judged tomorrow.
- Wrote 11, kept 9 (about 31-35 s):
  - split-16 and split-17, the hit's sequels (`priority`): the birthday dinner's real total with tax and tip ($192,
    $48 each for four, not $30); and "covering every birthday evens out" ($150 a year either way, unless one dinner
    costs more). split-18: New Year's Eve food on two paychecks (50/50 vs same share of pay, 2% each).
  - move-17: why a $30 payment on a $1,000 card takes 56 months (example 24%). move-18: why a $1,000 bonus shows
    $703.50 (22% supplemental withholding, Social Security, Medicare; withholding, not the final tax). move-19: why a
    summer job's withheld income tax can come back, only if you file.
  - race-06 (holiday cash saved vs spent: a 10-week head start), race-07 (a no-spend weekend every 4 weeks: 16
    weeks sooner), race-08 (start now at $40 vs wait 4 weeks then $50: for a $600 goal, now wins).
- Blind checks (three separate Opus subagents) recomputed every number. Fixes:
  - split-16: "most people plan for" became "you planned". split-17/18: on-screen labels matched to the voice.
  - race-07: "a month" became "every four weeks" everywhere (the math uses 4-week blocks); send line softened.
  - race-08: the takeaway now holds only for the $600 goal (the lines tie at $800 in week 20).
  - move-17: "your statement shows this" became "most statements estimate it" (Reg Z exceptions; the estimate uses
    the real minimum). move-19: "the IRS says to file" became "you may want to file"; deduction source now Pub 501.
  - **Dropped cheat-15 (money you might be owed) and cheat-16 (your first W-2)**: disputed again after one fix.
    cheat-15 first cited Treasury Hunt, which TreasuryDirect discontinued on Sep 30, 2025 (confirmed on its page),
    then overstated the DOL back-wage search (it lists only wages DOL already recovered). cheat-16's W-2 deadline
    is Feb 1, 2027 (Jan 31 is a Sunday), and its hook implied contractors get a W-2. Rewrite later with those fixes.
- Layout: checked stills of split-16, race-06, race-07, move-18 (and the dropped cheat sheets). race-07's lane
  label overlapped its total; shortened. Sheet lines over ~38 characters wrap to two rows and push the page off the
  card, and the safe-area test does not catch it: keep cheat lines short. Tests: 11 passed.
- Build: published 8 of 9 (the build caps at 8 a run); race-08 goes out with the next scheduled build. move-19
  rendered 40.7 s (at the limit). Stock: split 8 (the 2 sequels first), move 6, race 4 (5 after the next build),
  cheat 1, scam 2 and sendto 1 (3 days). Tomorrow: judge cheat/scam/sendto and write for whichever formats stay.
- Noted: today's 20:30 split was skipped on YouTube ("skipped": ["youtube"] in history); not investigated.

### Ideas (competitor study, Dec 17: @primateeconomics, @jimmydnp1ob, @clearthinkingclub on TikTok)

- @primateeconomics (81K median, 15 posts): no posts since Sep 12. Its 3x+ posts (inflation 4.7M, tariffs 1.5M) are a
  cartoon animal acting out one concept with one object. For us: a Money Move told with one repeated object
  (the same pizza slice as rent, tax, interest).
- @jimmydnp1ob (893 median, 13 posts since Dec 4): two 3x+ posts, both a short fairness opinion plus an explicit
  "send this to your partner" ask: "50/50 isn't fair if you don't make the same" 384K at 2.6% shares; a "tag the
  person" line 107K at 3.8%. Its generic money truths flop. For us: more income-gap splits (split-09, 10, 18) and a
  send line that names the partner or roommate in the first frame.
- @clearthinkingclub (47K median, almost all 5 s stills): one 3x+ post since Dec 3, a "screenshot this for the
  Christmas party" list (141.5K, 0.03% shares); its best share rate is again "tag your partner: 50/50 or by
  income?" (117K, 0.7%). For us: the 5 s page gets views and comments, not shares; the share driver across all
  three is the partner income split.
- No instructions found in any fetched caption or title.

## Ideas

Next experiments, in order (from finance-2026-12.md section 5; one a week, each in one slot):
1. Save Your Family's House (`family`): an invented beneficiary/TOD form, highlighter, "ask a lawyer in your state",
   send to your parents. Heavy state-by-state fact check; ranges only.
2. Two 18-year-olds (`age`): Two Friends rebuilt around the viewer's age and one choice they face now, cream paper.
3. I Bet You Can't (`bet`): a real finance-interview puzzle framed as a bet against the narrator, numbered.
Money Move topic list (write in this order, sequels to any hit first): why stores push their own cards, why
gift cards are free money for stores (breakage), why your paycheck comes every two weeks, why "0% for 12 months"
isn't always 0% (deferred interest), how a "free" trial makes money, why landlords ask for 3x the rent, the "you win $1,000,000" what-if (taxes), insurance as a pool.
