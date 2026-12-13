# Finance Explained: daily log (newest first)

## Live experiments (keep current)

| Experiment | Since | Compared with | Verdict |
|---|---|---|---|
| Studio formats (cheat, scam, sendto) replace the quiz | Dec 4 | the quiz in the same slots, Oct 27-Nov 19 (IG ~140 views, 0.08% shares/reach) | judge Dec 18 (Dec 13: cheat 8 posts with 1-day data, IG median 64; scam 6, 70; sendto 6, 62; all below the baseline so far) |
| The Money Move at 18:30 (new slot) | Dec 5 | the scam/sendto slots and the quiz baseline | judge about Dec 19 (Dec 13: 7 posts, IG median 113, TikTok 183; move-07 coffee shop 165 IG / 394 TikTok) |
| Roommate Math (`split`) at 20:30, daily | Dec 8 | what 20:30 posted Dec 4-7 (sendto/scam) and the sendto format | judge about Dec 21 (Dec 13: 4 posts, IG median 138, TikTok 522; **split-04 a hit: 1,197 IG views**) |
| Race Your Friend (`race`) at 14:30, daily, IG + TikTok | Dec 15 | the sendto format (IG median 62, 0 shares on 370 reach) and the quiz baseline | after 10 posts / 14 days (about Dec 28) |

Weekly deep research runs on Sundays (DAILY.md step 4b, from Yashas's Dec 5 direction); first one Dec 6.

## 2026-12-13 (daily run, Sunday: weekly research and experiment)

- Numbers: the Tracker ran Dec 13 03:14 UTC. Medians at 1 day (IG / TikTok views), Dec 4-11 posts:
  - split (4): IG 138, TikTok 522. **Hit: split-04 (the driver paid for all the gas, Dec 11) got 1,197 IG views on
    1,059 reach**, 9x the format's median and our best IG post yet (1 share, 1 save, 14.2 s watched of 31 s). TikTok
    352. [split-04 on IG](https://www.instagram.com/reel/Dg1IO5gvsFJ/).
  - move (7): IG 113, TikTok 183. move-07 (the busy coffee shop that loses money) 165 IG / 394 TikTok, 10.9 s watched.
  - scam (6): IG 70, TikTok 116, YouTube 97. No shares.
  - cheat (8): IG 64, TikTok 106. 2 shares on 523 reach. cheat-08 (FDIC sign) 52 IG.
  - sendto (6): IG 62, TikTok 112, YouTube 34. No shares on 370 reach.
- Dec 12's 12:30 cheat post was skipped: Daily Reels failed at 01:34 UTC on a date-bound test (test_rerender) in every
  brand, and the 19:43 retry ran past 12:30. Fixed elsewhere (the Dec 13 08:40 run passed). cheat-09 posted today.
- Followers: Instagram 40, TikTok 16, YouTube 2 (58, flat; next milestone 100). No text (no 10K post, no milestone).
- Stock before today (published, not posted): split 7, move 5, cheat 5, scam 4 and sendto 3 (alternating at 16:30).
- Wrote 9, kept 9:
  - split-14 and split-15, the hit's two sequels (`priority`, so they post Dec 14 and 15): gas vs snacks on a road
    trip for two ($110, $55 each, the snack friend still owes $25); and the cabin dropout ($1,200 for four, one drops
    out: they still pay $300, the other three pay $400, or find someone; "none of these is the rule").
  - move-15: why stores love selling gift cards (paid at sale, some never fully spent, CARD Act 5-year rule). Holiday
    timing. move-16: why a bank pays $200 to open an account (the deposit-loan gap, the fine print, a bonus usually
    counts as income).
  - race-01 to race-05, the new experiment (below).
- Blind checks (two separate subagents) recomputed every number (all right). Fixes:
  - split-15: "Neither" became "None of these" (three options).
  - move-15: "many shoppers spend more than the card" softened to "some" (only industry surveys). A dead FTC link and a
    CFPB link that redirected off-claim were replaced with the Reg E text, FDIC 2024 and a CFPB blog post.
  - move-16: three off-claim sources replaced (St. Louis Fed, IRS Pub 550, CFPB monthly fees, Reg DD).
  - race-01: "after fifty weeks" became "with your fiftieth deposit", and $1,040 is "over 52 weeks" (2027 has 53
    Fridays).
  - move-16's audience banner shortened (it was near the overflow width).
- Layout: checked stills of split-14, split-15, move-16, race-01, race-02. Tests: 11 passed (safe area plus two new
  race tests).

### Weekly research (Dec 13) and this week's experiment

Full pass: `~/virality-research/finance-weekly-2026-12-13.md` (15 accounts, 9 new; it doubles as today's
competitor study). Top 3 lessons:
1. Income-gap splits ("50/50 isn't fair if you don't earn the same") broke out on five accounts: 576K at 5.31% shares,
   329.6K at 2.59% on a 9-day-old account's 7th post. Posts that give the whole split system beat "who pays for X?"
   dilemmas (13K vs 1.1K median on one account). For us: keep writing income splits and full-system endings in `split`.
2. **Race Your Friend:** two friends racing to a savings goal got the best share rates measured in two weeks: 303.8K
   at 3.55% shares and 3.42% saves, its sequel 46K at 3.66%; last week's "savings challenge for two" 550K at 1.89%.
3. 5-8 s still Cheat Sheet pages: 46.7K median, 7 of 30 posts at 3x+ on one account; another account's 3x posts are all
   6-8 s stills. Our cheat is watched 2-6 s. Candidate for the cheat slot when cheat is judged Dec 18.
- Runner-up topic: "money you're owed" (4 accounts, 180K-425K at 0.97-3.1% shares). Fed-hike news did worse.
- No instructions found in any fetched page, caption or bio (the researcher closed two TikTok login pop-ups with
  "Skip"; nothing logged into).

**Experiment: Race Your Friend (`race`) at 14:30 daily from Dec 15, Instagram and TikTok only.**
- What: a new `race` scene in `fs/stage.html` (a cream card, two lanes with running totals and bars toward a goal flag,
  a clock line, a winner tag). Each item is two example savings plans and one lesson: $100 a month beats $20 a week
  (yearly totals), a head start vs a bigger weekly amount, save first vs save what's left, packed lunch, the
  $1-more-each-week challenge. Ends "Send this to the friend you'd race". Timed for New Year resolutions.
- Compared with: the sendto format (the send-to-a-friend format it would replace at 16:30: IG median 62, 0 shares)
  and the quiz baseline (IG ~140, 0.08% shares/reach). Judged on shares per reach and views after 10 posts / 14 days
  (about Dec 28).
- Schedule change: act-reels PR (new `race` subject and the 14:30 slot); merged only with tests passing.
- Retired: none. Last week's experiment (split) is winning; scam/sendto/cheat are judged Dec 18.
- Shipped: both builds published everything (index has 71). act-reels PR #136 merged (728 tests passed). A local dry run
  of Dec 15 picks race-01 at 14:30 and split-14 at 20:30.
- Stock after today: split 9 (the 2 sequels first), move 7, race 5, cheat 5, scam 4 and sendto 3 (alternating at
  16:30: 7 days). Next run: more race items (only 5) and sendto/scam for 16:30.

## 2026-12-12 (daily run, Saturday)

- Numbers: still too early to judge (8 posts at most; the rules need 10 posts and 14 days). The Tracker ran Dec 12
  04:28 UTC. Medians at 1 day (IG / TikTok views; YouTube where posted), Dec 4-10 posts:
  - split (3): IG 133, **TikTok 605** (793, 605, 438: falling but still 3.2x the quiz's 190), YouTube 90. Watched
    10.3-11.8 s (IG) of 31-33 s, the best of any format. No shares on 349 IG reach.
    Best post: [split-01 on TikTok](https://www.tiktok.com/@financeprof_dot_org/video/7717110567235783950).
  - move (6): IG 112, TikTok 174. 1 share on 1,283 reach (0.08%), 11 saves. move-06 (the raise) 113 IG, 9.1 s watched.
  - cheat (7): IG 71, TikTok 105. 2 shares on 473 reach (0.42%). Still falling: cheat-07 (free credit report, Dec 10)
    was 20 IG and 1.7 s watched.
  - scam (6): IG 70, TikTok 116, YouTube 97. No shares. scam-06 (loan forgiveness, Dec 10) 17 IG, 21 YouTube.
  - sendto (5): IG 46, TikTok 125, YouTube 34. No shares.
  - Instagram is sinking for everything but move and split: Dec 10 was cheat 20 and scam 17.
  - Hits: none (nothing at 3x a median with 1,000+ views; no 1% shares on 300+ reach).
- Followers: Instagram 40, TikTok 16, YouTube 2 (58, flat; next milestone 100).
- Stock before today (published, not posted; today's posts counted): cheat 6, move 7, split 7, scam 3 and sendto 4
  (alternating at 16:30: 7 days).
- Wrote 4, kept 4 (about 31-37 s):
  - scam-10: the "boss" who texts for gift cards (can't talk, keep it quiet, send photos of the codes). Call your boss
    on a number you have. Send to the coworker who'd do anything the boss asks.
  - scam-11: "your Social Security number is suspended" text (never suspended, no arrest threats, no gift cards or
    wires). Report at oig.ssa.gov. Send to your parents.
  - split-12: a $200 group gift, five friends, one can only chip in $20: $45 each for the other four, or a $180 gift.
    Send to the group chat planning the gift (holiday timing).
  - split-13: a $180 winter electric bill, one roommate works from home: $90/$90, or $60/$120 if $60 is the daytime
    use. Send to the roommate who works from home.
- Blind check (a separate subagent) recomputed every number (all right); split-12 and split-13 passed. Fixes:
  - scam-11: "Already paid? Contact your bank" was misleading for gift card and wire payments; beat 5 now says contact
    the company you paid through ("Call the gift card or wire company"). A dead OIG link was replaced with the OIG's
    2025-07-17 and 2026-08-31 scam alerts, plus the FTC's "your SSN isn't suspended" alert.
  - scam-10: the boss-impersonation claim now cites the FTC's Jan 2026 alert, and "the money is gone" the FTC's 2021
    post (the general gift-card page doesn't mention bosses).
  - split-13: "the laptop" became "the cooking" (a laptop uses little power).
- Layout: scam-11's red flag 3 marker pointed at a word not in the caption (preview error); fixed. Checked stills of
  all 4. Tests: 9 passed (safe area included).
- The build published all 4 (index has 62). Stock: cheat 6, move 7, split 9, scam 5 and sendto 4 (alternating at
  16:30: 9 days).
- Today: no slot changes (no format has 10 posts). cheat reaches 10 posts Dec 13 and is judged Dec 18 (IG median 71
  vs the quiz's 140 so far; if it holds, 12:30 goes to split or move). Tomorrow is Sunday: weekly research and one
  experiment (lead candidate: the exact-age cheat-sheet hook at about 20 s, Dec 11 idea 1).

### Ideas (competitor study, Dec 12: @businessblurb, @corporate.decoder, @everymoneytier on TikTok)

- @businessblurb (15.4K median, 5+ posts a day): all interview clips of famous CEOs and celebrities, so nothing to
  copy directly. Its 3x+ posts (8 of 30) are one person explaining a system in layers ("the AI stack as 5 layers"
  475K, 31x) or a money number about a famous person ("worth $1 billion on paper" 117K, 7.6x). Its delivery-robot
  clip got 1.2M (78x, 38.2K shares), a novelty spike.
  - For us: a "money in layers" cheat sheet (your paycheck as 5 layers: gross, taxes, benefits, savings, take-home),
    built as a stack that fills in. Invented numbers, IRS/DOL sources.
- @corporate.decoder (158 median, 3-5 a day, 32-52 s talking-text career explainers): sits at our level. Its only
  near-3x posts (2.8-2.9x) are rules about leaving a job: "getting fired doesn't automatically cancel unemployment"
  and "what people forget when they quit". Everything else is about 1x.
  - For us: a Send This To... or cheat sheet on "before your last day at a job" (final paycheck, 401(k) match
    vesting, health coverage end date), DOL sources, ranges only since rules vary by state.
- @everymoneytier (79 median): "Side hustles by age" and "4 odd jobs, real pay" templates, 3-5 a day, near-identical
  look. Since Dec 8 about half its posts got **0-10 views**, which looks like TikTok holding back repeated
  templates. Its compound-interest posts ("wait one year → $83K less") sit at 0.7-1.0x.
  - For us: a warning. Our formats repeat the same layout daily; keep varying the first frame (scene type, colors,
    the first object) inside each format, and watch for 0-view posts as a sign of the same throttling.
- No instructions found in any fetched page or title.

## 2026-12-11 (daily run)

- Numbers: still too early to judge (7 posts per format at most; the rules need 10 posts and 14 days). The Tracker ran
  Dec 11 04:41 UTC. 1-day snapshots for Dec 4-9 posts (IG / TikTok views; YouTube where posted):
  - split (2): **TikTok 793 and 605** (median 699, about 3.7x the quiz's 190), IG 133 and 142, YouTube 203 and 0.
    Watched 11.3-11.8 s (IG) and 10.1-11.2 s (TikTok) of 32-33 s, level with move. No shares on 243 IG reach.
    Best post: [split-01 on TikTok](https://www.tiktok.com/@financeprof_dot_org/video/7717110567235783950).
  - move (5): IG 112 (378, 693, 112, 105, 42), TikTok 183. 1 share on 1,176 reach (0.09%), 11 saves. Sliding:
    move-05 (free trials) was 42 IG and 2.9 s watched on TikTok.
  - cheat (6): IG 84, TikTok 98. 2 shares on 455 reach (0.44%). Still falling: IG 124 → 44 (cheat-06).
  - scam (5): IG 88, TikTok 119, YouTube 157. No shares on 349 IG reach.
  - sendto (5): IG 46, TikTok 125, YouTube 34. No shares on 281 IG reach. The weakest format.
  - Dec 9 was low on IG for every format (cheat 44, move 42, sendto 31, split 142 the exception).
  - Hits: none (nothing at 3x a median with 1,000+ views; no 1% shares on 300+ reach).
- Followers: Instagram 40 (+1), TikTok 16, YouTube 2 (58; next milestone 100).
- Stock before today (published, not posted; today's posts counted): cheat 5, move 7, split 6, scam 3 and sendto 2
  (alternating at 16:30).
- Wrote 4, kept 4 (about 35-41 s):
  - sendto-09: a $5 coffee can cost $40 (an example $35 overdraft fee). The Reg E opt-in rule: no overdraft fee on
    ATM or one-time debit buys unless you opted in; checks and autopay can still bring fees. "Ask: am I opted in?"
    Send to the friend whose balance is always near zero.
  - sendto-10: a 3% raise when prices rise an example 4% is a small pay cut ($1,500 vs $2,000 on $50,000; the pay
    buys about 1% less). Look up the CPI (BLS) before the review. Send to a coworker before review season.
  - cheat-14: stocks vs bonds vs funds in one page (the Dec 10 idea; categories only, no products, from Investor.gov).
  - split-11: a $900 house, four beds and a couch. Evenly it's $180 each; if the couch is half a share, it's $200 a
    bed and $100 for the couch. Send to the friend who always gets the couch.
- Blind check (a separate subagent) recomputed every number (all right) and passed split-11 as written. Fixes:
  - sendto-09: replaced a redirected CFPB link (now en-1037) and an off-claim one; the $35 fee is now sourced to the
    CFPB's Jan 2024 release ("typically $35"). It's still labeled an example fee.
  - sendto-10: the title now says "small pay cut" to match the hook, and the BLS real-earnings source was swapped.
  - cheat-14: a fund "usually" charges a fee, since some have a 0% expense ratio. Added the expense-ratio and NAV
    glossary sources. The historical risk and return claim is now cited to Investor.gov's asset allocation guide.
- Layout: cheat-14's first sheet had 3 wrapped lines and pushed the last line off the card. It now has 7 one-line
  rows and a one-line title. All 4 checked. Tests: 9 passed (safe area included).
- The build published all 4 (index has 58). Stock: cheat 6, move 7, split 7, scam 3 and sendto 4 (alternating at
  16:30: 7 days).
- Today: no slot changes (no format has 10 posts).
  - cheat reaches 10 posts Dec 13 and is judged Dec 18. If its IG median stays under the quiz's 140, 12:30 goes to
    split (TikTok median 699) or move.
  - sendto (IG 46, 0 shares) is the likeliest to lose its half of 16:30 when judged.

### Ideas (competitor study, Dec 11: @finance_with_stickman, @moneyideas30, @justrichit on TikTok)

- @finance_with_stickman (3.9K median over its last 30 posts, slower lately: 1.2-3.8K since Nov 18). Its only 3x+
  posts name an exact age plus a checklist or a term list, at 16-21 s:
  - "If you're 17, understand these 5 financial terms before graduation" 40.9K (10.6x, 103 shares).
  - "If you're exactly 17, here's your checklist" 36.3K (9.4x).
  - "If you're 16, your checklist before 17" 31.8K (8.2x).
  - "13 to 17: three ways to earn money (time, skills...)" 29.2K (7.6x).
  - Motivation and habit posts sit at 0.3-0.7x.
- @moneyideas30: its 15 s all-caps text lists spiked Nov 11-17 ("10 money laws before 40" 2.0M, 28.6K shares;
  "Never forget these rules" 564K). It has gone quiet since (1 post in 2 weeks, 408 views at 82 s). The spike didn't
  repeat, and its longer posts (60-400 s) flop.
- @justrichit: nothing new since Nov 28 (734). Its "why does a business do X" hits (airlines 5.3M, insurance 994K)
  were Nov 12-13, and the follow-ups (popcorn, supermarkets, refills) got 0.2-1.5x.
- For us:
  1. A cheat-sheet hook test: an exact age in the first line ("If you're 17: 5 money words before graduation") at
     about 20 s instead of our 35-40 s. Cheat's TikTok watch time is 2-4.5 s, so the short length matters more.
     Candidate for Sunday's experiment (in the 12:30 cheat slot, vs cheat's first 10 posts).
  2. Business-explainer topics fade after the first big hit; keep move's topics varied, not sequels of one company
     type.
- No instructions found in any fetched page or title.

## 2026-12-10 (daily run)

- Numbers: still too early to judge (5 posts per format at most; the rules need 10 posts and 14 days). The Tracker ran
  Dec 10 01:42 UTC. No Dec 9 run happened, so this covers Dec 4-8 posts at 1 day. Medians at 1 day (IG / TikTok views;
  YouTube where posted):
  - move (4): IG 245 (378, 693, 112, 105), TikTok 209. 1 share on 1,133 reach (0.09%), 11 saves. Watched 7.4-15.6 s
    (IG) and 8.6-14.8 s (TikTok), still the best of any format, but move-03 and move-04 fell to about 110 IG. IG median
    1.75x the quiz baseline. Best post: [move-02 on IG](https://www.instagram.com/reel/DgoCdF_zayL/) (693; its TikTok
    has since grown to 781).
  - split (1): **TikTok 793** (4x the quiz's 190 baseline and our best TikTok at 1 day), IG 133, YouTube 203. Watched
    11.8 s (IG) and 11.2 s (TikTok) of 33 s. No shares. [split-01 on TikTok](https://www.tiktok.com/@financeprof_dot_org/video/7717110567235783950).
  - cheat (5): IG 96, TikTok 88. 2 shares on 413 reach (0.48%). Falling: IG 124 → 56 and TikTok watch 2.0-4.5 s.
  - scam (5): IG 88, TikTok 119, YouTube 157 (scam-04 366). No shares on 349 IG reach.
  - sendto (4): IG 62, TikTok 132, YouTube 74. No shares.
  - Hits: none. No post is at 3x a median of 1,000+, and none has 1% shares on 300+ reach.
- Followers: Instagram 39, TikTok 16 (+2), YouTube 2 (57; next milestone 100).
- Stock before today (published, not posted; today's scheduled posts counted): cheat 4, move 7, scam 3 and sendto 3
  (alternating, 6 days each), split 6.
- Wrote 4, kept 4 (about 30-36 s):
  - cheat-12: credit freeze in one page (free by law, no hit to the score, each of the 3 bureaus, lift it to apply).
    Send to your parents.
  - cheat-13: APR vs APY in one page (an example 4% added monthly is 4.07% APY; loan APR can include fees).
  - split-10: one $3,600 trip, two paychecks ($4,000 and $2,000): 50/50 is $300 each (7.5% vs 15% of pay); the
    same share of pay is 10% each ($400 and $200). The "for two" idea from Dec 8.
  - move-14: why a store pays a fee so you can pay later (a $200 order, 4 × $50, an example 4% fee, so the store gets
    $192; the pitch is more sales, bigger orders; late fees). Timed for holiday shopping.
- Blind check (a separate subagent) recomputed every number (all right). split-10 passed as written. Fixes:
  - cheat-12: "most new lenders" can't see a frozen report, since existing creditors still can. Beat 3 now says
    "doesn't lower your credit score", because a score can still change during a freeze. Added the FTC 2018
    law FAQ and CFPB sources.
  - cheat-13: APY is what you'd earn in a year "at that rate", since savings rates vary.
  - move-14: what's on screen was right. Sources: the CFPB 2022 report (merchant fee 3.1-3.8%), plus the
    St. Louis Fed and Richmond Fed for "paid up front, minus fees". The caption now credits the CFPB and the
    Federal Reserve.
- Before the check, three audience banners came near or over move-12's 52-character overflow, so I shortened them
  to 33-35 characters.
- All 4 checked. Tests: 6 passed (safe area included).
- **Build incident, fixed.** The push build began during a GitHub API outage (503/504). `fs/build.py` read the failed
  index.json download as "nothing published", so it re-rendered the first 8 items (scam-01 to sendto-03) and
  overwrote index.json with only those 8. The poster would have run dry from the next schedule. Fixes:
  - Restored index.json from the 50-entry copy downloaded this morning plus the 8 re-rendered entries. All 150 video
    assets were still on the release.
  - `published_index()` now retries 4 times and then stops the build. Only "release not found" means empty. New
    `tests/test_build.py` covers it (3 tests).
  - The fixed build then rendered the 4 new items.
- Stock after the build (index has 54): cheat 6, move 8, scam 3, sendto 3 (alternating: 6 days each), split 7.
- Today: no slot changes (no format has 10 posts). What to watch:
  - cheat reaches 10 posts about Dec 13 and is judged Dec 18. It's trending below the quiz baseline (IG 96 vs 140),
    so if that holds, 12:30 goes to the best format (move or split) or the next experiment.
  - split's TikTok start (793) needs more posts before it means anything.

### Ideas (competitor study, Dec 10: @smarterchoicevs, @whatifplus, @how.money.thinks on TikTok)

- @smarterchoicevs (15.8K median, about 3 a day, 15 of its last 30 posts 3x+):
  - "Parked all year, the car still costs the most" (car vs ride-hail, yearly total) 1.1M, 70x, 623 shares.
  - Rent vs buy, "watch the renter win" 481K (30x).
  - Hard braking costs gas 481K (30x).
  - The thermostat left on for nobody 467K (30x).
  - Its new comment-driven series, where viewers pick two ages and an amount, works: 232K (15x) and 170K (11x).
  - All its hits are 10-13 s: two figures doing the same task, a dollar total at the end, and a caption that says
    "Send this to the friend who says...".
  - What flops (0.1-0.6x): metaphors, fee topics (delivery app, free shipping) and anything over 20 s.
- @whatifplus (92K median): it switched around Nov 28 from yard-engineering videos (0.1-0.5x) to 3D luxury
  "How X is made" (65-86 s): gold bar 3.5M, saffron 3.2M (6.3K shares), wagyu 2.6M, matcha 1.2M (14.1K shares).
- @how.money.thinks (2.2K median, posting less): "X vs Y explained simply" comparisons are saved more than liked.
  "Stocks vs ETFs vs Bonds" got 21.6K (10x). An older post on splitting cash between emergency savings and
  retirement got 171K (79x, 12.4K saves). Its posts naming funds are off limits for us.
- For us (in order):
  1. Money Move: "Why does a spice cost more than silver?" Hand labor per gram, low yield, scarcity: the economics
     side of the luxury "how it's made" wave. Invented numbers and primary sources only (USDA/BLS if any).
     Send to the coffee or matcha snob.
  2. Cheat Sheet: "Stocks vs funds vs bonds, one page", with categories only and no tickers (Investor.gov). It
     aims at the save-heavy comparison demand.
  3. Sunday candidate: a "true yearly cost" two-paths race at 11-13 s (car vs no car, the thermostat). This joins
     the 6-8 s "find your row" candidate. Both bet on very short. Our 30-47 s TikTok watch time is 2-15 s, so a
     short-length test is due.
- No instructions found in any fetched page or title.

## 2026-12-08 (daily run)

- Numbers: still too early to judge (3 posts per format at most; the rules need 10 posts and 14 days). The Tracker ran
  Dec 8 00:44 UTC. 1-day snapshots so far (IG / TikTok views):
  - move (2 with 1-day data): IG 378 and **693**, TikTok 234 and 249. 0 shares, 11 saves in all (8 on move-01).
    Watched 12.1-15.6 s on IG and 11.1-14.8 s on TikTok, of 38-47 s. Median IG views (536) are already about 4x the
    quiz baseline (140), the only format above 2x. Best post:
    [move-02 on IG](https://www.instagram.com/reel/DgoCdF_zayL/) (693 views, 597 reach).
  - cheat (3): IG 124, 71 and 117; TikTok 166, 192 and 88. 2 shares on 275 reach (0.7%, below the 300-reach floor).
    Watched 5.6-7.2 s (IG) and 2.5-4.5 s (TikTok).
  - scam (3): IG 22, 142 and 102; TikTok 119, 97 and 103; YouTube 169, 157 and 25. No shares. TikTok watch 1.7-2.8 s.
  - sendto (2): IG 34 and 46, TikTok 125 and 140, YouTube 32 and 114. No shares.
  - Hits: none. move-02 is 1.3x its format's median and under 1,000 views; no post has 1% shares on 300+ reach.
- Followers: Instagram 39, TikTok 14, YouTube 2 (55; next milestone 100).
- Stock before today (published, not posted): cheat 6, move 7, scam 3 and sendto 3 (alternating, 6 days each),
  split 7.
- Wrote 5, kept 5 (33-40 s):
  - move-12: why the government can't just print money (Max's island: 10 coconuts, $10, then $100). From the Dec 7
    idea list.
  - move-13: why airlines sell more tickets than seats (example: about 5 in 100 don't show). Volunteers come first.
    Bumped without volunteering, you may be owed money. Ask for the written statement of your rights. The
    "why does a business do an odd thing" shape (@justrichit's 295x overbooking hit), timed for holiday flights.
  - scam-09: the grandparent "I'm in jail, don't tell Mom" text with a cash pickup.
  - sendto-08: five $12.99 subscriptions are $779.40 a year, plus a one-minute statement check.
  - split-09: couples, 50/50 vs the same share of pay ("yours, mine, ours"), from today's competitor study.
  - New story props in `fs/stage.html`: `plane`, `coconut`.
- Blind check (two separate subagents) recomputed every number (all right) and replaced 6 dead or off-claim links:
  - St. Louis Fed (move-12).
  - FTC family-emergency scams, plus the 2021 cash-pickup alert (scam-09).
  - FTC free trials and auto-renewals (sendto-08).
  - CFPB joint accounts (split-09).
  - The DOT and 14 CFR 250 links were confirmed.
- Fixes from the check:
  - move-12: inflation is the price rise, not the money ("pushes prices up. That's inflation"). "The island got no
    richer."
  - move-13: the caption gives bumping pay as 2x or 4x the one-way fare up to $1,075 or $2,150, not "a share". The
    script says "about five empty seats on a typical flight" and "many airlines".
  - scam-09: the code word is credited to the FBI, not the FTC, and the cash pickup is "one way these scams get paid".
  - sendto-08: the title no longer implies one $12.99 costs $779.40.
  - split-09: the comparison is 50/50 vs the same share of pay (three accounts is how, not the split). Check marks
    were removed so neither split looks right, and the tags reset at beat 2.
- All 5 checked. Tests: 6 passed (safe area included).
- The first build failed the safe-area test: move-12's 52-character audience banner ran outside the frame with the
  Linux runner's fonts (it passed on the Mac). I shortened it to "anyone curious why we can't print money", and the
  rebuild published all 5.
- Stock after the build: cheat 6, move 9, scam 4, sendto 4, split 8.
- Today: no slot changes (no format has 10 posts). Watch: if move keeps 3x+ the quiz baseline through 10 posts
  (about Dec 14), it earns a second slot.

### Ideas (competitor study, Dec 8: @money.lied, @thesheetflow, @market.narratives on TikTok)

- @money.lied (2.3K median; the account behind our Roommate Math experiment):
  - Its two biggest are couples money "systems": "Every couple needs 4 bank accounts" (421K, 183x, 22,100 reposts,
    about 5%) and "How to split your paychecks as a couple" (661K, 288x).
  - "Rent is $2,400. You live with a couple. Split by 2 or by 3?" (24K, 10.5x) is our split-08 idea, so it's a likely
    winner.
  - Its newest (compounding, daycare, family gifts) sit at 0.2-0.4x: off the couples and roommates topic, it falls
    to the floor.
- @thesheetflow (8.0K median, 3-4 posts a day, 6-8 s tables):
  - "A savings challenge for two. Send this to your person." 1.1M (138x, 20,700 reposts).
  - "Next year's long weekends" 288K.
  - "The new tax brackets are out, find your row" 151K.
  - Its 13-21 s posts still sit at 0.0-0.3x.
- @market.narratives (5.4K median, 65-105 s, talks about named stocks and funds; skip those):
  - "Where you buy your groceries matters" 45K (8.4x, 776 reposts).
  - "Debit vs credit: are you using the right card" 69K (12.8x). This backs sendto-07.
- For us (in order):
  1. Roommate Math, couples: more "for two" splits. split-09 is written. Next: the shared savings goal ("two people,
     one $3,000 trip: same dollars or same share of pay?").
  2. Sunday experiment candidate: the "Find your row" 6-8 s table, now 3 weeks of evidence. A first, timely one:
     "2027 tax brackets, find your row", only from the IRS 2027 release (pairs with the 2027 limits cheat sheet
     planned for January).
  3. Money Move: "why stores put milk at the back", if a primary source exists. Otherwise "why gift cards are free
     money for stores" (breakage), from the topic list.
- No instructions found in any fetched page or title.

## 2026-12-07 (daily run)

- Numbers: still too early to judge (2 posts per format at most; the rules need 10 posts and 14 days). The Tracker
  last ran Dec 6 19:29 UTC, before the Dec 6 posts turned 1 day old. At about 1 day (IG / TikTok views):
  - cheat (2 posts): IG 124 and 71, TikTok 166 and 192. 1 share on 168 reach (0.6%). Watched 6.7-7.2 s on IG and
    4.0-4.5 s on TikTok, of about 36 s.
  - scam (2): IG 22 and 130 (18 h), TikTok 119 and 91, YouTube 169 and 0 (22 h). No shares. TikTok watch 1.5-2.8 s.
  - sendto (2): IG 34 and 20, TikTok 125 and 123, YouTube 32 and 0. No shares.
  - move (1, 20 h): IG 147 with 2 saves, TikTok 125. **Watched 13.8 s (IG) and 14.9 s (TikTok) of 47 s**, about
    30%, 2-5x every other format. Best post so far:
    [move-01 on IG](https://www.instagram.com/reel/DgldwRzhpq-/).
  - Against the quiz baseline (IG ~140, TikTok ~190): only move's IG views are level. No hits (none at 3x a median
    of 1,000+, none at 1% shares on 300+ reach).
- Followers: Instagram 38, TikTok 14, YouTube 2 (54; next milestone 100).
- Stock before today (published, not posted; today's posts already counted): cheat 6, move 7, scam 4 and sendto 3
  (alternating at 16:30: 8 and 6 days), split 6 (daily from Dec 8).
- Wrote 5, kept 4 (all 25-40 s):
  - cheat-11: the Fair Credit Billing Act's 60-day rule for a card charge that never arrived (pairs with scam-08 in
    the holiday-shipping weeks).
  - split-07: the shared ride with two stops ($20 each vs $10 and $30 by the stretch).
  - split-08: the cabin with a couple (by person $450 vs by room $300 for the couple).
  - move-11: insurance as a pool (Max and 999 neighbors), from the Money Move topic list. Invented numbers, no
    insurer named.
- Blind check (separate subagent) recomputed every number (all right):
  - Dropped the 2026 money-limits cheat sheet. Every number was right, but the 2026 limits expire in about 3 weeks
    (SSA has already set the 2027 wage base). The card-dispute sheet took its id, cheat-11.
  - cheat-11 fixes:
    - The hook now says "You may have 60 days from your statement" and "credit card".
    - The dispute letter must arrive within the 60 days.
    - Sources: Reg Z 1026.13 and Reg E 1005.11.
  - move-11 fixes:
    - "a small sure cost beats..." became "trade a small sure cost for protection from...". The expected cost is
      higher, so "beats" read as advice.
    - Neutral send-card text.
    - Better sources: NAIC actuaries, healthcare.gov loss ratio.
  - split-07: "Say each half costs $20", because real fares aren't linear.
  - split-08: neutral tag colors, so neither split looks favored.
  - All 4 checked. Tests: 6 passed (safe area included).
- Stock after the build: cheat 7, move 8, scam 4, sendto 3, split 8.
- Today: no slot changes (no format has 10 posts). Roommate Math starts tomorrow at 20:30.

### Ideas (competitor study, Dec 7: @null.monolith, @wealth.explained2, @nolledge on TikTok)

- @null.monolith has stalled. The account that set our Money Move bar (367K median over its last 28) posted nothing
  from Jul to Oct, and its four newest (Oct 24 to Dec 7) sit at 4.5K-26K (0.0-0.1x). Its old 3x+ hits were all
  "how Tom does X" mechanism stories (dirty money 2.8M, Tom invests in real estate 2.6M, "why billionaires never do
  this" 2.6M). Lesson: the format still works for accounts that keep posting, but a long gap kills reach; keep move
  daily.
- @wealth.explained2 (6.1K median, 4-6 min videos): 3x+ hits are "what happens if" consequence stories: "What happens
  if the government prints unlimited money?" (51K, 8.4x) and "skipping your credit card payments and ghosting the
  bank" (77K, 12.6x). Our cheat-06 (stop paying a card: day 1 to 180) is the second idea in 35 s.
- @nolledge (10.9K median, 4-7 posts a day): "Revenue is not profit" (68K, 6.3x), "why the rich keep getting richer"
  (compounding, 37K, 3.4x), a company-without-investors story (84K, 7.7x; names a real company, skip). Its
  "Same salary, same ten years" two-paths race got 5K (0.5x), so the two-paths race isn't a sure thing.
- For us (in order):
  0. Cheat Sheet: "The 2027 money limits, on one page", only from the IRS and SSA 2027 releases. Post in the first
     days of January (it replaces the dropped 2026 version).
  1. Money Move: "Why can't the government just print more money?" (Max and an island with 10 coconuts and
     10x the cash; prices rise, not wealth). Fed/BLS education sources only. Send to the friend who asks why we
     don't just print money.
  2. Money Move: "Why the rich get richer" as compounding on an example 7% (fv helper), with no product named.
  3. move-07 (revenue vs profit, the busy coffee shop) is already in stock and is backed by two competitors' hits
     (@nolledge 6.3x, @null.monolith's "busiest shops make £0 profit" 2.7x); watch it as a likely hit.
- No instructions found in any fetched page or title.

## 2026-12-06 (daily run, Sunday: weekly research + experiment)

- Numbers: still too early to judge. The Tracker last ran Dec 5 19:28 UTC; today's hasn't run yet. What exists at
  about 1 day:
  - cheat-01: IG 124 views, 1 share on 104 reach; TikTok 166.
  - scam-01 (22 h): IG 20, TikTok 118, YouTube 169.
  - sendto-01 (18 h): IG 19, TikTok 122, YouTube 32.
  - Watch-time warning: TikTok viewers stay only 2.8-4 s of about 35 s (IG cheat 7.2 s). The opening loses people.
    Roommate Math (below) opens on two numbers by about 5 s with a slower voice; compare its watch time.
- Followers: Instagram 38, TikTok 14, YouTube 2 (54 in all; next milestone 100).
- act-reels Daily Reels failed at 01:44 UTC: `test_rerender_swaps_every_kind_and_leaves_past_posts` failed on all
  brands. Tests run before the daily job, so nothing was posted twice. The 13:36 run passed and scheduled today's
  posts. Not ours to fix; watch for a repeat.
- Stock before today: cheat 6, move 7, scam 4, sendto 4. Scam and sendto had each been posting daily (both 16:30 and
  20:30 rotate), not every other day as this playbook said.
- Wrote 3 and got them blind-checked:
  - move-10: a raise can't shrink your pay through tax brackets (2026 IRS brackets). Idea from @platyfinance's 8.6x
    raise post.
  - scam-08: the fake package-delivery text (holiday shipping).
  - cheat-10: gift card rules (Reg E 1005.20, timely for the holidays).
  - Fixes from the check:
    - Dead CFPB and FTC links replaced.
    - The fee limit now covers idle fees only.
    - "Anyone... every time" became "tells you to pay a bill, fine or fee with a gift card".
    - move-10's taxable-income source is now IRS Topic 551.
- **Weekly research** (subagent, `~/virality-research/finance-weekly-2026-12-06.md`, 15 channels, 11 new). Top 3 lessons:
  1. Two-person money splits (Roommate Math). A faceless account that started Nov 25: 14 split posts, 5.0K median
     vs 2.2K for its other topics, shares 2.0-3.7%. The same story re-told opening on two numbers went from 4.4K to
     51K.
  2. "Find your row": a 6-8 s single-table cheat sheet with no voice. One account: 36K median at 8 s or less vs 1.1K
     at 13-21 s. Views and saves; few shares.
  3. "Same X. Same Y. Different Z.": an 11-13 s two-paths race with running totals. 27K median. Reach and comments,
     about 0.05% shares, weak on YouTube.
  - Runner-up: money news within 48 hours, but only when it changes the viewer's own money (Fed Dec 9, CPI Dec 10,
    the student-loan autopay deadline Dec 31).
  - Most of last week's accounts have stalled (@null.monolith, @justrichit, @wealthbywei); @nolledge is still growing.
- **Experiment shipped (fully automated): Roommate Math (`split`)**, daily at 20:30 from Dec 8 (act-reels PR #121,
  pytest 528 passed, merged). 16:30 keeps alternating scam/sendto.
  - New `split` scene in `fs/stage.html`: a cream card, a serif headline with a colored verdict, two people under a
    house or table outline, and price tags that change on cue. Voice speed 0.92 (slower).
  - New test in `tests/test_items.py`.
  - split-01 to 06: rent by room size, the salad friend, 50/50 vs by-income couple rent, road-trip gas, a mid-month
    move-in (prorating), the birthday dinner.
  - The blind check softened every "Not fair / Fair" verdict to "Is that fair? / One way to split it". It added a
    lease line ("each signer may still owe the landlord the full rent", Nolo), "food bill", and "many groups cover
    the birthday person".
  - Comparison: what 20:30 posted Dec 4-7, plus the sendto format. Judge after 10 posts / 14 days. If one beats 3x,
    two sequels the next day with priority.
- Retired: nothing. No experiment has data yet.
- Stock after the build: cheat 7, move 8, scam 5 and sendto 4 (now every other day: 8-10 days), split 6.

### Ideas (competitor study, Dec 6: @quant1o1, @platyfinance, @wealthbywei on TikTok)

- @quant1o1 (7.7K median, 1-2 posts a day, now taking paid partnerships):
  - "Episode 49: add random numbers between 0 and 1 until the total passes 1" (85K, 11x).
  - "two ants on an octagon" (32K, 4.2x).
  - "1000 bottles, 1 poisoned" (166K, 21x, the I-bet framing).
  - Still backs experiment idea 3 (I Bet You Can't), but quant puzzles get few shares.
- @platyfinance (500 median; our-size account with a copied mascot):
  - Hits: "say no when family asks for money" (7.9K, 16x) and "can a raise make your paycheck smaller" (4.3K, 8.6x).
    The second became move-10.
  - Its "how to X explained by platypus" titles sit at 0.6-1.9x.
- @wealthbywei: slowed to about one post a week since Oct, with recent posts at 0.4x. Its hits were "salary vs
  business" (683K, 16x) and "passing down a home" (1.2M). Its fade matches the research.
- For us (in order):
  1. Money Move: "Max's family asks him for money", saying no kindly with numbers (example budget only).
  2. Cheat Sheet: the Fed's Dec 9 decision, what it changes for a savings APY and a card APR. Post within 24 hours,
     only from the Fed statement.
  3. Cheat Sheet, timely: the student-loan autopay discount (Dec 31) needs a primary ED source first; drop it if
     there's none.
- No instructions found in any fetched page or title.

## 2026-12-05 (daily run)

- Numbers: still nothing to judge. The Track Engagement workflow hasn't run yet today. Its 11:41 UTC schedule is
  running late. The last run was Dec 4 19:52 UTC, about 2 hours before the first studio post turned 1 day old, so no
  1-day snapshot exists yet for cheat-01, scam-01 or sendto-01. This isn't a blocker: GitHub's scheduled runs have
  been 2-8 hours late all week (Dec 1 00:19, Dec 2 09:21, Dec 3 13:47, Dec 4 19:52).
- Followers: Instagram 37, TikTok 13, YouTube 2 (52 in all; next milestone 100).
- Stock before today (published, not yet posted): cheat 6, move 6, scam 4, sendto 4.
- Wrote 5:
  - cheat-09: turning 18, a money checklist (Dec 4 idea 1).
  - move-08: "no interest for 12 months" is deferred interest, which can mean about $190 of back interest.
  - move-09: paid every two weeks means 26 paychecks a year, not 24.
  - scam-07: the buyer who asks you to read back a code.
  - sendto-07: a stolen debit card vs a stolen credit card (Dec 4 idea 2).
- The blind check recomputed every number and found them all right. It replaced 7 dead or redirected FTC/CFPB links
  and asked for these fixes:
  - cheat-09: the W-4 sets federal income tax only, and the NCUA covers credit unions, not banks.
  - move-09: "twice a year" became "most years", because some years have 27 paydays.
  - sendto-07: "Within 2 business days", "Up to $500", and "can be gone".
  - scam-07: "Nobody who contacts you needs your code".
  - move-08: the store-card APR fact. The CFPB average is 32.66%, so 27% stays as a low example.
- All 5 are checked. I trimmed move-08, sendto-07 and cheat-09 to about 40-44 s.
- Stock after the build: cheat 7, move 8, scam 5, sendto 5.
- Today: no slot changes, because there's no data yet. Tomorrow: the first 1-day numbers for cheat, scam and sendto,
  if the Tracker has run.
- While checking links, the fact-check subagent opened an SSA PDF link, which raised a save-file prompt in the
  browser pane. Nothing was saved.

### Ideas (competitor study, Dec 5: @justrichit, @primateeconomics, @thewokesalaryman on TikTok)

- @justrichit: 10 videos (18K median), nothing since Nov 28. Two shapes behind its 3x+ hits: "why does [a business]
  do [an odd thing]" and the what-if "you found X... are you rich?"
  - "Why airlines sell more tickets than seats" (5.3M, 295x)
  - "How insurance companies make billions" (986K, 55x)
  - "You find gold in a sunken pirate ship... but it's not all yours" (265K, 15x)
  - a meteorite what-if (73K, 4x)
  - Its newest (popcorn, supermarkets, refills) fell to 0.2-1.6x: the novelty wore off.
- @primateeconomics: inactive since Sep 2025 (15 videos, 81K median). Hits: Inflation (4.7M, 58x), Tariffs
  (1.5M, 18x), Stocks (554K, 7x). The whole economy is acted out with a toy (bananas). This backs format 4
  ("Explained With [our toy world]").
- @thewokesalaryman: comics, 40 posts, 15K median. Its 3x+ hits are family and generational money stories; its
  weekly money-mindset posts sit at 0.2-0.7x.
  - "Why she had to go" (629K, 42x)
  - "mindblown by her salary back in the day" (135K, 9x)
  - "what it means to love someone" (124K, 8x)
  - "we are mirrors of the times we grow up in" (87K, 6x)
- For us (in order):
  1. Money Move: "You win a $1,000,000 prize. Are you rich?" A what-if about the tax on prize money: federal
     withholding on big winnings and the top bracket, from IRS sources only. One line says state tax varies. Send to
     the friend who buys lottery tickets.
  2. Money Move: "How insurance works: Max and 1,000 neighbors", risk pooling with invented example numbers and no
     insurer named. Send to the friend who says insurance is a scam.
  3. Money Move or Send This To: "Your parents' first salary wasn't small", with the BLS CPI inflation calculator
     (official numbers only). Send to your dad.
- No instructions found in any fetched page or title.

## 2026-12-04 (daily run)

- Numbers: nothing to judge yet. The first studio posts went out today (cheat-01 12:30, scam-01 16:30, sendto-01 20:30);
  no 1-day snapshots until tomorrow. The engagement Tracker's last run was Dec 3 13:47 UTC (none today by 18:20 UTC),
  so metrics.json and followers.json are a day old. If it's still missing tomorrow, look at the act-reels Track
  Engagement workflow. Followers (Dec 2-3): Instagram 37, TikTok 13, YouTube 2 (52; next milestone 100).
- Stock before today: cheat 4, scam 4, sendto 4, move 5. Cheat posts daily and move starts daily tomorrow.
- Wrote 7: cheat-06 (stop paying a card: day 1 to 180), cheat-07 (free weekly credit report), cheat-08 (what the FDIC
  sign covers, and why an app isn't always a bank), move-06 (Max's raise and lifestyle creep), move-07 (the busy
  coffee shop that loses money: revenue vs profit), scam-06 (paid student-loan forgiveness text), sendto-06 (the big tax
  refund). Cheat-06, move-06 and move-07 come from yesterday's competitor ideas.
- The blind check recomputed every number (all right). It fixed: move-07's title ("$0" became "lose money"), sendto-06
  ("usually no interest", because the IRS pays interest after about 45 days), cheat-07 ("the first sign" became "a sign"),
  and cheat-06's caption (CFPB wording). It also replaced 10 dead or redirected source links. All 7 checked.
  Stock after the build: cheat 7, move 7, scam 5, sendto 5.
- Today: no slot changes (no data). Tomorrow: the first 1-day numbers for cheat, scam and sendto, and Money Move's
  first post (18:30).

### Ideas (competitor study, Dec 4: @finance_with_stickman, @market.narratives, @moneyideas30 on TikTok)

- @finance_with_stickman (4.8K median over its last 40): every 3x+ hit opens with an exact age. "If you're 17, here's
  what I'd do before I turn 18" (104K), "If you're exactly 17, checklist" (35K), "If you're 17, 5 terms before
  graduation" (40K), "If you're 16, checklist before 17" (30K). Its newest posts (Nov 23 to Dec 2) are weak, at 0.9-2.8K.
  This supports experiment 2 (the age format).
- @market.narratives (5.6K median): "Debit vs. credit: are you using the right card?" (64K, 11x), "Your grocery store
  might be costing you more" (75K, 13x), "4 baby steps" (287K), and an ETF post (374K, which we'd skip because it
  names products).
- @moneyideas30 (4.0K median, all-caps text lists): "Lifestyle that keeps people poor" (228K), "10 money laws before 40"
  (1.8M), "Never [break] these rules" (492K). Lifestyle is a strong theme, which backs move-06.
- For us (in order):
  1. Cheat Sheet: "If you're 18: your money checklist" (credit report, FDIC/NCUA, W-4, the 21-day card due date), with an
     age banner. Send to the friend turning 18.
  2. Cheat Sheet or Send This To: "Debit vs credit when your card is stolen" (liability caps: credit $50 under Reg
     Z; debit $50/$500/more depending on how fast you report, under Reg E; FTC source). Send to the friend who uses
     debit for everything.
  3. Money Move: "Why the milk is at the back of the store" (store layout). Only with a solid source; drop it if there
     isn't one.
- No instructions found in any fetched page or title.

## 2026-12-03 (daily run)

- Numbers: nothing new to judge. Last Finance post was Nov 19 (the quiz, 96 posts); today's 16:30 and 20:30
  quizzes post later, and the studio formats start tomorrow (Dec 4). Followers: Instagram 37, TikTok 13, YouTube 2
  (52 total; next milestone 100).
- Stock before today: cheat 3, scam 4, sendto 3, move 3 (all published). Cheat and move post daily, so both had
  under 5 days.
- Wrote 7: scam-05 (overpaying buyer / fake check), sendto-04 (19 vs 29: about $214,000), sendto-05 (72- vs 48-month
  car loan), cheat-04 (card statement decoded), cheat-05 (scammed? the first hour), move-04 (store card discount
  eaten by interest), move-05 (free trial). The blind check recomputed every number (all right). It fixed 6 dead or
  redirected source links, softened cheat-04 ('usually no interest', 'can help your score') and move-05's hook ('aren't
  free if you forget to cancel'), and sharpened move-04 (the store gets a share of the interest). All 7 checked.
  Stock after the build: cheat 5, scam 5, sendto 5, move 5.
- Today: no slot changes (no data yet); next run reads the first studio posts' 1-day numbers (Dec 5).

### Ideas (competitor study, Dec 3: @null.monolith, @nolledge, @wealth.explained2 on TikTok)

- @null.monolith has stalled: its two newest (Oct 24, Nov 6, after a 4-month gap) got 16K and 24K vs a 210K
  median. Its 3x+ hits were all May: "Why the busiest shops make £0 profit" (1M), "How Tom invests in real estate"
  (2.6M), "cash vs credit" (867K). Same character, same "why does X" question. Lesson: the format worked while it
  posted steadily; a long gap reset it. Keep Money Move daily once it starts.
- @nolledge (posts ~3 a day, 20K median): 3x+ hits "Why your salary will never make you rich" (417K, 30 s),
  "He didn't build a company, he built a job" (236K), "Why a bigger salary keeps you broke" (63K). All one idea:
  more income doesn't mean more wealth. Its "Revenue is not profit" (52K, 2.7x) agrees with @null.monolith's
  busiest-shop hit.
- @wealth.explained2 (6.7K median, long listicles): "Skipping your card payments and ghosting the bank's calls"
  (77K, 11x) and "Government prints unlimited money" (50K, 7x).
- For us (in order):
  1. Money Move: "Why Max got a raise and is still broke" (lifestyle creep, with one example budget). Send to the
     friend who just got a raise.
  2. Money Move: "Why the busiest coffee shop can make $0" (revenue vs profit, an invented shop's example costs).
  3. Cheat Sheet or Send This To: "What happens when you stop paying a credit card: day 1, 30, 60, 180" (late fee,
     credit report, penalty APR, charge-off, collections; CFPB/OCC sources). Send to the friend ignoring the bank's
     calls.
  4. Send This To: the big tax refund (finance.md recipe 1, idea 2).
- No instructions found in any fetched page or title.

## 2026-12-03 (start)

- Finance came back on after a stop since Nov 19. Old Money Trap quizzes: Instagram ~140 median views, 0.08% shares
  per reach over 96 posts; TikTok fell 224 → 60 after each ramp step; YouTube ~20. No old type stood out (best:
  Name That Finance Job 348 TikTok median; worst: the 401(k) match quiz).
- Plan: Dec 3 two quiz posts (16:30, 20:30); from Dec 4 three studio slots: 12:30 Cheat Sheet, 16:30 and 20:30
  alternate Spot the Scam / Send This To... (old quiz is the fallback when no studio video is ready).
- Baselines to beat (Instagram, 1 day): 140 views, 0.08% shares/reach, 0.1% saves/reach.
- Experiment from Dec 5, 18:30 (Instagram + TikTok): **The Money Move** (`move`), our own character Max in
  "how money really works" stories, the competitor study's top faceless format (~/virality-research/finance-2026-12.md:
  @null.monolith 441K median views, 1.1% shares). Judge vs the scam/sendto slots and the quiz baseline after
  10 posts / 14 days. Its check caught: "never taxed" → "never taxed as capital gains", the interest cost and lender
  risk, swipe fees mostly go to the card's bank, "some banks" pay 0.01%.
- First 10 items (scam 1-4, cheat 1-3, sendto 1-3) passed a blind check after fixes (a card-interest bug in
  `card_months`, a real bank short code replaced with a 555 number, "unpaid" card debt, "days or weeks").

### Blind-check brief (copy for every new batch)

> You are an independent fact-checker for short educational money videos aimed at US high school and college
> students. Read /Users/yashasdev/finance-studio/items.json and check ONLY these ids: <ids>. Everything the viewer sees
> or hears is in "beats" (say = spoken, cap = caption, add = on-screen elements), "scenes" and "caption", plus title,
> hook, send, ask. "facts" lists the author's sources: don't trust them, verify independently against primary
> sources (FTC, CFPB, IRS, SSA, FDIC, NCUA, myFICO, DOL, Investor.gov...). Recompute every number. Flag anything
> misleading, overstated, advice-like, a guarantee, or naming/implicating a real company (including real short codes,
> phone numbers or domains). Don't edit the file. Report per id: PASS, FIX (exact replacement wording/numbers) or
> FAIL, with source URLs.

## Ideas

Next experiments, in order (from finance-2026-12.md section 5; one a week, each in one slot):
1. Save Your Family's House (`family`): an invented beneficiary/TOD form, highlighter, "ask a lawyer in your state",
   send to your parents. Heavy state-by-state fact check; ranges only.
2. Two 18-year-olds (`age`): Two Friends rebuilt around the viewer's age and one choice they face now, cream paper.
3. I Bet You Can't (`bet`): a real finance-interview puzzle framed as a bet against the narrator, numbered.
Money Move topic list (write in this order, sequels to any hit first): why stores push their own cards, why
gift cards are free money for stores (breakage), why your paycheck comes every two weeks, why "0% for 12 months"
isn't always 0% (deferred interest), how a "free" trial makes money, why landlords ask for 3x the rent, the "you win $1,000,000" what-if (taxes), insurance as a pool.
