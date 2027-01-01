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
| Race Your Friend (`race`) at 14:30, daily, IG + TikTok; also 16:30 (+YouTube) from Dec 21 | Dec 15 | the sendto format (IG median 62, 0 shares on 370 reach) and the quiz baseline | **judged Dec 29: in between** (15 posts, IG 143 / TikTok 198 vs 138 / 183, 0 IG shares): extended, judge Jan 5 |
| 3 posts a day instead of 5 (12:30 cheat and 14:30 race end Dec 23) | Dec 24 | total weekly views and followers of the 5-a-day weeks | Jan 20 (act-reels WATCHLIST item 17). cheat is **retired early** (IG median 78 vs the quiz's 138); race is judged on its 16:30 slot alone |
| The Bet (`bet`), every other day at 16:30 (+YouTube) | Dec 27 | race on the other days in the same slot, and splits' shares per reach | after 10 posts (bet-01 posted Dec 27; bet-02/03 Dec 29/31; bet-04 dropped Dec 29 after failing two checks; race fills in when none is) |
| Winter splits posted first (`season` tag in `fs/build.py`) | Dec 24 | non-seasonal splits in the same 18:30/20:30 slots, the 2 weeks before (IG 374, TikTok 263) and during | after 10 seasonal posts / 14 days (about Jan 7); Dec 31: 8 posted (split-18, 37-43), 2 in stock (split-44, 45), so 10 posted by about Jan 2 |
| Situation openers on new splits (`"opener": "situation"`: frame 0 and first words name a dated situation, amounts after; `fs/experiment.py` compares) | Dec 31 (items from Jan 1) | untagged splits in the same 18:30/20:30 slots, same weeks and the 2 weeks before (IG 256, TikTok 257) | after 10 tagged posts / 14 days (about Jan 15-19); some early ones carry the AI label (until Jan 8). Jan 1: 1 tagged item (split-46), 0 posted |

Weekly deep research runs on Thursdays from Dec 24, 2026 (Sundays before; DAILY.md step 4b, from Yashas's Dec 5 direction); first one Dec 6.

## 2027-01-01 (daily run, Friday)

- Numbers (Tracker Dec 31 18:58 UTC; Dec 31's posts not in yet). Day-1, last 14 days (IG / TikTok median views):
  - split (20): IG 226, TikTok 262. No new hit by the rule: Dec 30 splits 114 and 109 IG at under a day (30-31%
    watched). Best still split-04/06 (1.2K), split-40 922 (near-hit, under 1,000).
  - race (12 in the window): IG 138, TikTok 198; Dec 30 race-17 IG 7 / TikTok 135 at under a day, 13-16% watched
    (the lowest watched share this week). Judge Jan 5.
  - bet (1 measured): bet-01 IG 175, TikTok 265, YouTube 84. bet-02 (Dec 31) not in yet.
  - Quiz baseline IG 137.5 / TikTok 182.5.
- Followers: Instagram 44 (+0 since Dec 23), TikTok 18, YouTube 2 (64). No milestone, no text.
- YouTube blocker unchanged: today's Daily Reels (run 53141203041) failed again only on the YouTube retry ("not
  available on the Free plan"); money's IG + TikTok posts are scheduled and recorded. Texted Dec 30: not again. The
  02:54 UTC Health check also failed (not money-specific; not ours to fix).
- Schedule unchanged: today 16:30 race-18, 18:30 and 20:30 split-44/45 (winter, so winter posted reaches 10 today:
  split-18, 37-45; judge the winter tag about Jan 7 as planned); tomorrow 16:30 bet-03.
  16:30 runway: bet-03 Jan 2, race-19 Jan 3, race-20 Jan 4, then nothing.
- Stock before writing (published, not in history): split 8 (4 days), race 2, bet 1, cheat 3 and move 4 (retired).
- Wrote 6 drafts, kept 1 (separate Opus blind checks, ids and path only; a fresh checker for each pass):
  - **split-46, one pizza** ($24, 8 slices; you eat 2, your friend 6: $12 each, or $3 a slice, $6 / $18). PASS on
    check 1. Situation opener ("Ordering pizza tonight?"). Written as split-47 and renumbered. 36 s.
  - Dropped, never committed (disputed after one fix):
    - the drive back after break, gas by who's in the car ($36, 300 miles, you out at mile 100: $18 each, or $6 / $30).
      Check 1 flagged mile-marker labels the voice never said. Check 2 flagged "$30 for your friend" as reading like a
      payment, and a head shown at the beat's start before it was spoken.
    - groceries at store-brand prices ($200, $20 of name-brand extra: $100 each, or $90 / $110). Check 1 flagged the
      flipped "$20 more" label and an unspoken "÷ 2". Check 2 flagged the same two things as the drive.
    - the January security deposit ($1,500, rents $600 / $900: $750 each, or $600 / $900 like the rent). Check 1 found
      "one month of your own rent" only works when the deposit equals a month's total rent. Check 2 flagged that the
      your-numbers beat gave no formula, "total" was dropped from the voice, and the send card's "Before you sign the
      lease." was never spoken.
    All three are worth rewriting from scratch with today's lessons. The deposit one needs its general rule spoken:
    "each pays their rent ÷ total rent × the deposit".
- Build fix: run 53161117132 failed in the whisper check (PyAV 19.2.0, released since Dec 31, dropped the
  `metadata_errors` argument faster-whisper 1.2.1 passes). Pinned `av<19` in requirements.txt (the Mac runs 18.1.1);
  the next build (53161969189) passed and published split-46.
- Stock after this: split 9 (4.5 days, under the 5-day target; write splits first next run), race 2, bet 1.
- Lessons (new): say "you pay $X, your friend pays $Y" in the recap, never "$Y for your friend" (it reads as a
  payment); key a head to the word where the voice says it, not `"at": 0`; a general "your own numbers" rule must
  work for any numbers and be spoken; the send card's `text` counts as unspoken on-screen text to some checkers;
  a banner over ~32 characters fails the safe-area test ("college students getting a ride back to
  campus after break" → "anyone riding back after break"); a sub under "You" needs no verb ("gets out" read "You gets
  out"); mile markers ("Miles 1 to 100") count as unspoken labels when the voice says "the first hundred miles".
- Next run: the 16:30 slot runs dry after Jan 4. Write a bet episode (ideas: a month without delivery apps, a
  rematch) or race items before then, depending on the Jan 5 race verdict (race has 0 IG shares in 15+ posts, so a
  bet episode is the better bet). Keep splits at 5+ days with situation openers; a paid-weekly rent split fits
  today's competitor lesson.
- Instructions aimed at me in any content: none found.

### Ideas (competitor study, Jan 1: @null.monolith, @money.habits2, @money.lied on TikTok; @moneyideas30 failed in yt-dlp, "account private or embedding disabled": drop it from the rotation)

- @null.monolith (median 476K over its newest 30): a recurring named character carries its biggest posts: "Tom's
  Charity" 4.7M and 62.1K reposts (about 1.3% of views, Dec 26), with "Tom's Ferry" 257K and "Tom's Car PARK
  Business" 601K the same week; "Why the Rich Look Broke on Paper" 1.2M. Idea within formats we run: The Bet already
  uses the same two friends; give them names in the title and keep them across episodes ("Sam and Jo's $500 bet").
- @money.habits2 (median 413 over 14): "Rent is monthly. Your paycheck is weekly." 147.1K (356x its median, Dec 27);
  its follow-ups on the same weekly-pay theme 1.8-2.0K (4-5x). Idea: a split where one roommate is paid weekly and
  the other monthly ("Paid weekly, rent due monthly?"), with a situation opener.
- @money.lied (median 457 over 30): situation and goal headlines win, amount-first posts don't. "Before you move in
  together, agree on these 3 numbers" 50.7K (2,118 reposts), "$27,560 saved as a couple in 2027" 29.7K, "Save $10,000
  together in 2027" 3.1K; the "You take home $X. Your partner takes home $Y." openers sit at 197-471. Supports the
  situation-opener experiment that starts with split-46/47.
- No instructions to me found in any of this content.

## 2026-12-31 (daily run, Thursday: weekly research + experiment)

- Numbers (Tracker Dec 30 18:41 UTC; Dec 30's posts not in yet). Day-1, IG last 14 days (median views; shares/reach):
  - split (19 in the brief's 14 days): IG 256, TikTok 257; shares/reach about 0.15%. **Near-hit, not a hit by the rule:**
    Dec 28 18:30 split-40 (winter airport ride, AI-labelled) 922 IG on 834 reach, 0 shares (3x median, but under 1,000).
    Dec 29 splits: split-41 (snow shoveling) 117 IG / 271 TikTok; split-42 (winter-break bills, 44 s) 35 IG at 17 h,
    267 TikTok, 19% watched on IG (the longest split, the lowest watched share: keep splits under ~40 s).
  - race (13): IG 143, TikTok 198, 0 IG shares. Judge Jan 5.
  - bet (1): bet-01 IG 226 latest (175 day 1), TikTok 271, YouTube 102. bet-02 posts today 16:30.
  - Retired, for reference: cheat 104, move 134, scam 108, sendto 115 (14-day medians). Quiz baseline IG 137.5 / TikTok 182.5.
- Followers: Instagram 44, TikTok 18, YouTube 2 (64). No milestone, no text.
- YouTube blocker unchanged: today's Daily Reels (run 52916796599) failed again on the YouTube retry for every brand
  ("not available on the Free plan"); money's IG + TikTok posts for today are scheduled and recorded. Already texted
  Dec 30 (docs/texted.json): not texted again.
- Schedule unchanged: today 16:30 bet-02, 18:30 split-43 (winter), 20:30 split-26 (AI label); tomorrow 16:30 race-18.
  16:30 runway: race-18 Jan 1, bet-03 Jan 2, race-19/20 Jan 3-4; nothing after Jan 4 unless a bet episode is written
  or race is judged (Jan 5).
- Stock before writing (published, not in history): split 8 (4 days), race 3, bet 1 (bet-03), cheat 3 and move 4
  (retired). Winter: 8 posted (split-18, 37-43), 0 in stock.
- Wrote (separate Opus blind checks, ids and path only; two passes each):
  - **split-44, snow-cancelled flight** (room $160, plus a $40 late checkout that only your friend uses: $100 each, or
    the room evenly and the checkout to who used it, $80 / $120). Check 1 FIX (unspoken labels: "Or split it another
    way?", the scene's "Two ways to split", "shared", "whole bill"). Check 2 PASS. Written as split-45, renumbered.
    Winter, until Feb 28. About 43 s with the stand-in voice.
  - **split-45, one checked bag home from the holidays** ($40; three quarters of what's inside is your sister's: $20
    each, or $10 / $30). Check 1 FIX ("one quarter of the bag" shown under You before the voice said it). Check 2 PASS.
    Winter, until Jan 20. 37 s.
  - Dropped, never committed (disputed after one fix): a drive back after break, gas by miles ridden together ($36,
    300 miles, you out at mile 100: $18 each, or $6 / $30; check 2 still flagged "$24 to your friend" as reading like a
    payment), and a grocery run with the roommate's name brands ($200, $50 of name brands that would cost $30 as store
    brands: $100 each, or $90 / $110; check 2 found "split what the store brands would cost" heard as only $30). Both
    worth rewriting from scratch: the gas one (sequel angle to split-40's 922-view airport ride) with "friend alone: $24"
    and the per-person gas spelled out; the grocery one framed as "the whole run at store-brand prices".
- Stock after this: split 10 (5 days), of which winter 2 (split-44, 45): winter posted reaches 10 about Jan 2.
- Lessons (new): say the scene's title ("Two ways to split") in the recap beat, or a checker flags it; an apostrophe
  in an `on` key never matches ("person's." → "persons."); "X to your friend" next to a number reads as a payment
  between them; "what the store brands would cost" needs "the whole run at" in front of it.
- Daily competitor study folded into the weekly pass today (it covers 8-15 channels), so no separate 2-3 accounts.
- **Weekly research (Thursday), separate Sonnet subagent:** `~/virality-research/finance-weekly-2026-12-31.md`
  (re-measured nolledge, smarterchoicevs, thesheetflow, money.lied, money_mindset_you; new: moneywithbrendan,
  backd.daily, money.habits2, moneysecrets_tv, twoworlds04, liftyourmoney and others; TikTok only, logged out).
  Top 3 lessons:
  1. Name the pair and the start date, then the stakes, in the first 10-12 s (nolledge friend-worded posts median
     165.6K vs 23.5K for the rest; gym bet 1.5M to 3.1M, 5.06% shares; a copycat, backd.daily, 1.1M on 669 followers).
  2. Pairs need a number each and a total ("$200 each = $10,000 together": 2.1M, 2.28% shares, vs 120K / 0.21% for the
     same account's solo version a day later; one pair of posts).
  3. Put the situation in the headline, not the amounts: money.lied "Before you move in together, agree on 3 numbers"
     50.3K (110x its median, 4.18% shares); money.habits2 "Rent is monthly. Pay is weekly." 144.9K (354x);
     thesheetflow's Jan 1 minimum-wage table 1.3M (101x).
- **Experiment shipped (fully automated, inside the split format, no new slot): situation openers.** From Jan 1 every
  new split carries `"opener": "situation"`: frame 0 and the first spoken words name a dated situation in words
  ("Moving in this January?"), amounts after. Rule in DAILY.md step 3, enforced by
  `tests/test_items.py::test_situation_openers_lead_with_the_situation`; measured by the new `fs/experiment.py`
  (`python -m fs.experiment opener situation --format split --since 2027-01-01`, tests in `tests/test_experiment.py`).
  Compared with untagged splits in the same 18:30/20:30 slots over the same weeks and the 2 weeks before (IG 256,
  TikTok 257 day-1 medians). Judge after 10 tagged posts / 14 days (first ones post after the 8 older splits ahead
  in the queue, about Jan 5; so about Jan 15-19). The label test also runs until Jan 8: half the early ones may carry
  the AI label. Candidates B (bet: "all of 2027" title card) and C (race: each-and-together end card) wait: bet has
  no new episode, race is judged Jan 5.
- Retired experiments: none lost this week (winter splits judged about Jan 7, race Jan 5, the label test Jan 9).
- Next run: write splits with the situation opener (a rewrite of today's dropped gas and grocery splits fits it:
  "Driving back after break?", "Splitting groceries this week?"); decide on a new bet episode before Jan 4 (16:30
  runs out of race and bet after race-20 on Jan 4) or judge race Jan 5 as planned.
- Instructions aimed at me in any content: none found (research subagent and today's data).

## 2026-12-30 (daily run, Wednesday)

- **Blocker, texted Yashas once:** since Dec 29, Buffer refuses every YouTube post on every brand ("Automatic publishing
  to YouTube is not available on the Free plan right now. Use notification scheduling (Notify Me) instead, or upgrade").
  Daily Reels has failed on the YouTube retry since (runs 52625395471, 52696294747). Instagram and TikTok still post, but
  the Dec 29 16:30 Finance post (bet-02) was never scheduled ("posting time has passed; skipping it"): bet-02 now posts
  Dec 31, bet-03 Jan 2. YouTube numbers stop until he changes the plan or settings. Recorded in `docs/texted.json`.
- Numbers (Tracker Dec 29 19:02 UTC). Day-1, IG since Dec 16 (median views, shares/reach, saves/reach, watched share):
  - split (21): IG 273, 0.15%, 0.04%, 32%; TikTok median 228 (n=18). Best still split-04/06 (1.2K IG). No new hit:
    Dec 28 18:30 split-40 (winter airport ride) 301 IG at under a day, 34% watched.
  - race (15): IG 143, 0 shares, 0.27% saves, 33%; TikTok 196. Judge Jan 5 (extended Dec 29).
  - bet (1): bet-01 IG 175, 39% watched (the best watched share), TikTok 265, YouTube 84.
  - Retired: cheat 88, move 115, scam 117, sendto 113. Quiz baseline IG 137.5, TikTok 182.5.
- Followers: Instagram 44, TikTok 18, YouTube 2 (64). No milestone.
- Schedule unchanged: today 16:30 race-17, 18:30 split-24 (AI label), 20:30 split-25; tomorrow 16:30 bet-02.
- Stock before writing (published, not in history): split 9 (4.5 days), race 3, bet 2, cheat 3 and move 4 (retired).
  Winter splits in stock: 0; posted so far 7 (split-18, 37-42), so 3 more needed by about Jan 7.
- Wrote two winter splits, kept under about 40 s (the last four winter splits ran 43-51 s):
  - **split-43, the space-heater electric bill** (usually $60, $120 this month and the only change is the roommate's
    heater: $60 each, or the usual $60 evenly and the $60 jump to the heater's owner, $30 / $90). Check 1 FIX (unspoken
    "Or the heater pays the jump?" head; "$120 ÷ 2" ahead of the voice; "heater's owner"; neutral title). Check 2 PASS.
    Written as split-44 and renumbered. Winter, until Feb 28. 35 s.
  - A January rent-raise split ($2,000 to $2,200; rooms $1,200 / $800: $100 each, or like the rent 60/40, $120 / $80)
    was dropped: check 1 FIX (unspoken "small room" label, early "big room", 60/40 not explained, send line leaned to one
    side); check 2 FIX again (even split framed as a command, "raise × each person's share of rent" unclear). Disputed
    after a fix, so dropped, never committed. Worth rewriting from scratch with "One way / Another way" framing.
- Stock after this: split 10 (5 days), winter 1 (needs 2 more by about Jan 7: write winter first next run).
- Next run: 2 winter splits (one framed "One way / Another way" from the first draft), and decide whether to write a new
  bet episode (bet stock ends Jan 2; race fills in).
- Lessons (new): an on-screen label that the voice never says ("small room", "Or the heater pays the jump?") counts as
  showing early; say it or drop it. A ratio ("60/40") needs its source spoken. A "÷" in a cap is one letter but the voice
  says "divided by", so write "divided by" in the cap when a number follows it. Keys must use only a-z 0-9 $ % . ,
  (a ":" in a key never matches).
- act-reels checkout again had the local `.venv` symlink change; pulled with --autostash.

### Ideas (competitor study, Dec 30: @market.narratives, @corporate.decoder, @everymoneytier on TikTok)

- @market.narratives (4.2K median over 30): every 3x+ post is the cost of an everyday food habit, not its ETF posts:
  "where you buy your groceries matters more than you think" 240K views and 5,149 shares (about 2.1% of views, Dec 7),
  "fast food isn't so cheap anymore: a $20 lunch five times a week adds up" 134K (1,235 shares), the grocery store
  quietly draining your wallet 49K, saving for a home 64K. Fund-pick posts sit at 1.3-3K. Idea within formats we run: a
  split or bet built on groceries (shared groceries where one roommate buys name brands; a bet on cooking vs takeout
  lunches), since food-habit math is what gets sent.
- @corporate.decoder (145 median) and @everymoneytier (70 median, "What $X actually leaves in city A vs city B"): no
  outliers, small accounts. The salary-by-city format gets nothing; drop both from the rotation.
- No instructions to me found in any of this content.

## 2026-12-29 (daily run, Tuesday)

- Numbers (Tracker Dec 28 21:40 UTC; Dec 28's posts not in yet). Day-1 medians, last 14 days (IG / TikTok views):
  - split (18): IG 276, TikTok 263, IG shares/reach 0.15%. No new hit: Dec 27 splits 124 and 143 IG at under a day.
  - race (15): IG 143, TikTok 198, YouTube 24; **0 IG shares on 15 posts** (saves 0.26% of reach).
  - bet (1): bet-01 175 IG, 265 TikTok, 84 YouTube (the best YouTube day-1 since Dec 15), 0 shares.
  - Retired, for reference: cheat IG 88, move 115, scam 117, sendto 113. Quiz baseline IG 137.5, TikTok 182.5.
- **Race Your Friend judged at 14 days (since Dec 15): in between.** Views sit just above the quiz (143 vs 138 IG, 198 vs
  183 TikTok), far from the 2x bar (about 280 / 380), and shares are below it (0 vs 0.08%). Extended 7 days, judge Jan 5.
  No slot change: 16:30 already alternates race with The Bet, and race stock (4) covers it. Write no more race for now.
- Followers: Instagram 44, TikTok 18, YouTube 2 (64). No milestone, no text.
- Schedule unchanged: today 16:30 bet-02, 18:30 split-41 (winter), 20:30 split; tomorrow 16:30 race.
- Stock before writing (published, not in history): split 12, of which today posts 2 (5 days left), race 4, bet 2 (bet-02
  today, bet-03 Dec 31), cheat 3 and move 4 (retired). Winter splits in stock after today: 0.
- Wrote (four separate Opus blind checks, ids/path only):
  - **split-42, winter-break bills** (internet $60, heat and electric $90; you were away 2 of the 4 weeks: $75 each, or
    internet evenly and heat and electric by weeks each of you was here, $15 per person per week: $60 / $90). Check 1 FIX
    ("this month's" not said, ÷ 2 head early, recap didn't say whose $60/$90, own-numbers line read as advice, "internet
    runs either way" now "costs the same either way"). Check 2 PASS; applied its optional beat 3 wording. Winter, until
    Jan 31. About 44 s with the stand-in voice: over the 40 s target, watch its watched share.
  - A New Year's Eve night-in split ($120, $36 of it midnight pizza, one friend leaves at 10: $30 each, or $21 / $33) was
    dropped: check 2 found the "stay till midnight" label keyed on "midnight." fired on the earlier "pizza at midnight."
    Disputed after a fix, so dropped; never committed (it would have expired Jan 1 anyway).
  - **bet-04 (eight weeks of winter) dropped for good.** New attempt: check 1 FIX (counterfactual said "your friend wins"
    right after "You win", now "would have won"; three banners keyed before the voice reached their number); check 2
    confirmed every number again but FIX (the why panel shows $375 at the start of the beat; "FRIEND NEEDS $20" up a
    second early). Code stays with `CHECKED = None`, never built. bet stock ends with bet-03 on Dec 31; race fills in.
- Lessons (new): key every banner or label to the LAST number or word it shows, never an earlier word in the line; an
  `on` key with a period ("midnight.") also matches an earlier sentence that ends in the same word. Bet episodes keep
  failing on timing, not math: the next episode should be written with one banner per spoken number.
- Next run: write 2 winter splits (needs 4 more posted by about Jan 7; idea from today's study: January rent goes up,
  who absorbs the raise when rooms differ) and a new bet episode (a month without delivery apps, or a rematch).
- act-reels checkout again had the local `.venv` symlink change; pulled with --autostash.

### Ideas (competitor study, Dec 29: @primateeconomics, @smarterchoicevs, @thesheetflow on TikTok)

- @smarterchoicevs (11.9K median over 30, 9-14 s "Same X. Same Y. Different choice" two-path clips): its 3x+ posts are
  almost all winter objects (the small heater 1.3M, Dec 23; "one scoop away from his car" 1.5M; AWD can't stop 190K;
  kettle on a windshield 154K) plus a car-every-few-years one (489K). Shares stay near 0.1-0.2% though. Its "Next video:
  YOU DECIDE, comment 2 ages + a monthly amount" posts reach 116-190K: viewers pick the numbers for the next video. Idea
  for later (a new series, so it would need Yashas's review): "comment your two incomes and rent, we split it next".
- @thesheetflow (6.5K median, 6-8 s saveable tables): 3x+ posts are timed to the calendar: "Is your state on the list?
  check your first paycheck of the year" 902K (Dec 28), the new January brackets 284K, 2027 payday Fridays 143K (322
  shares), days off to request 70K (330 shares, 0.47%). Its "Send this to your person before New Year" got 8.4K: a third
  account where a send line in the caption doesn't carry a post. Supports timing splits to this week (January rent, the
  first paycheck of the year).
- @primateeconomics: nothing since Sept 12; its outliers are months old (inflation 4.7M, tariffs 1.5M). Inactive: drop
  it from the rotation.
- No instructions to me found in any of this content.

## 2026-12-28 (daily run, Monday)

- Numbers (Tracker Dec 27 17:29 UTC; Dec 27's posts not in yet). Day-1 medians, last 14 days (IG / TikTok views):
  - split (16): IG 288, TikTok 228, YouTube 21. No new hit: Dec 25 20:30 (split-37, ski weekend) ended day 1 at 688 IG,
    0 shares (3x would be 864). Dec 26 splits (one AI-labelled) 130 and 138 IG at under a day.
  - race (14): IG 144, TikTok 197, YouTube 29. Started Dec 15, so 14 days is tomorrow: judge it Dec 29 (level with the
    quiz's 137.5 IG / 182.5 TikTok on views so far).
  - Retired, for reference: cheat IG 78, move 114, scam 117, sendto 111.
- Followers: Instagram 44, TikTok 18, YouTube 2 (64). No milestone, no text.
- Schedule unchanged: today 16:30 race-16, 18:30 split-40 (winter), 20:30 split-23; tomorrow 16:30 bet-02. No slot changes
  (label test keeps both split slots through Jan 8).
- Stock before writing (published, not in history; today's posts already recorded): split 11 (5.5 days), race 4 (enough with
  bet alternating), bet 2 (bet-02 Dec 29, bet-03 Dec 31), cheat 3 and move 4 (retired). Winter splits in stock: 0 again.
- Wrote (three separate Opus blind checks per pass, ids/path only):
  - **split-41, paying to shovel snow** (rewrite of the idea dropped Dec 27, fresh wording): $50 a storm, driveway $30,
    sidewalk $20, only the roommate has a car: $25 each, or sidewalk evenly and driveway to the car's owner, $10 / $40.
    Check 1 FIX (head showed "$50" before the voice; "You pay half the driveway, with no car" argued against one option;
    say "fifty dollars"). Check 2 PASS. Winter season until Feb 28. 39 s.
  - A New Year's Eve co-host split ($120, you invite 2 and your roommate 6: $60 each, or $12 a person: $36 / $84) was
    dropped. Check 1 FIX (head showed "$120" early; "$12 a person" sounded like guests pay). Check 2 FIX again: beat 2's
    `"on": "$12"` matched inside "$120" (find_word takes the first word that contains the key), so the answer showed early.
    Disputed after a fix, so dropped; it expires Dec 31, so no time to rewrite.
  - **bet-04, eight weeks of winter** (`Winter8` in `fs/bet_eps.py`, tests added): you save $70 a week, your friend has $90
    left minus $25 a delivery; your $150 car battery in week 4; lead swaps weeks 3, 4, 7; you win $410 to $345; one fewer
    delivery in week 7 and your friend wins ($355 first). Check 1 FIX (unspoken banners: "friend takes the lead", $225,
    "$5 short"; the 9 s "1 FEWER" banner read as a real result). Check 2 confirmed every number but FIX again: that banner
    still ran 9 s over the next beat. Disputed after a fix, so **not built**: the code stays with `CHECKED = None` (an
    unchecked episode is never built), now with the banner at 2.6 s. Tomorrow's run can send it to a fresh two-pass check
    as a new attempt, or write a different episode. bet stock runs out after Dec 31 (race fills in).
- Lessons (new): an `on` key that is a prefix of an earlier number ("$12" in "$120", "$10" in "$100") fires early; key on
  the next word instead. Scene heads show from the first frame, so a head with a number must start without it and reveal
  the number with an `on`. 55 s is long for a bet: trim words before adding spoken banners.
- Winter experiment: 5 posted (split-18, 37, 38, 39, 40), 1 in stock (split-41). Needs about 4 more by Jan 7.
- Competitor study below. act-reels checkout again had the local `.venv` symlink change; stashed, pulled, restored.

### Ideas (competitor study, Dec 28: @finance_with_stickman, @wealthbywei, @businessblurb on TikTok)

- @finance_with_stickman (3.6K median over 30 posts, stick-figure teen money tips): all 3x+ posts are from November
  ("If You're 17, understand these 5 financial terms" 42.7K, "If you're 16, here's your checklist before 17" 34.4K). December
  posts get 232-6.5K. Its Dec 27 "Send This To The Friend Who Says I'll Pay You Back" got 817 (1 share): a send line in the
  title doesn't carry a post by itself (same as @nolledge, Dec 26). Age-in-the-hook ("If you're 17") is its repeat pattern.
- @wealthbywei (24.9K median; calm narrated money-manners clips): 3x+ posts are about how people behave around money
  ("the most valuable thing at a fine dining table" 176.6K; how you talk to children about money 155.2K, 1.8% shares;
  salary vs business 230.9K). Its own restaurant-bill post ("the way you handle a restaurant bill says more about your
  character") got 14.9K, under its median. Supports our angle: the bill split works as arithmetic people can use, not as a
  lecture on character.
- @businessblurb (8.5K median): reposted tech/news interview clips; nothing for us. @moneyideas30 could not be read
  (yt-dlp: account private or embedding disabled); drop it from the rotation.
- No instructions to me found in any of this content.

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

## Ideas

Next experiments, in order (from finance-2026-12.md section 5; one a week, each in one slot):
1. Save Your Family's House (`family`): an invented beneficiary/TOD form, highlighter, "ask a lawyer in your state",
   send to your parents. Heavy state-by-state fact check; ranges only.
2. Two 18-year-olds (`age`): Two Friends rebuilt around the viewer's age and one choice they face now, cream paper.
3. I Bet You Can't (`bet`): a real finance-interview puzzle framed as a bet against the narrator, numbered.
Money Move topic list (write in this order, sequels to any hit first): why stores push their own cards, why
gift cards are free money for stores (breakage), why your paycheck comes every two weeks, why "0% for 12 months"
isn't always 0% (deferred interest), how a "free" trial makes money, why landlords ask for 3x the rent, the "you win $1,000,000" what-if (taxes), insurance as a pool.
