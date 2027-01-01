# Blog draft 13: Should I run even splits in a marathon?

Status: Published by the blog writer on 2027-01-01. Live at https://raceproof.ai/blog/even-splits-marathon.

| Field | English | Spanish |
|---|---|---|
| Slug | even-splits-marathon | (same) |
| Title | Should I run even splits in a marathon? (39) | ¿Ritmo parejo o salir rápido en el maratón? (43) |
| SEO title | Should you run even splits in a marathon? The data (50) | ¿Ritmo parejo o salir rápido en el maratón? Datos (49) |
| Meta description | In 78,912 Boston finishers, a fast start was linked to hitting the wall 26.6% of the time vs 1.5%. What pacing research shows, and its limits. (142) | En 78,912 corredores de Boston, salir rápido se asoció con chocar con el muro el 26.6% de las veces, frente al 1.5%. Qué dice la investigación. (143) |
| Cover | 59.5 min: "slower finish for strong positive splitters than even pacers, Boston" (Pacing) | 59.5 min: "tardaron más los que se frenaron mucho en Boston" |
| Dates | Page date Tue Jan 5, 2027 (live in the posts table from Jan 1); carousel Thu Jan 7, 2027 or the next free research blog slot | |

Why this question: #13 in the ranked table and the highest one without an article (#1 to #3 and #5 to #12 are published; #4 marathon taper is marked "write last"). No queue study document carries an "updates_article" field, and no change requests from Jonathan were found (no doc comments, no Gmail). The library has 8 rows that answer it, including the table's main studies (Dong & Li 2026, Ramos-Campo 2026, Sha 2024) and the two rows added for this question (Santos-Lozano 2014, Deaner 2015).

Words: 1,135 English (title to CTA, counting FAQs). Spanish written separately; every number identical in text and figures (checked by build.py). 3 figures in Pacing green (#008A6C, tint #D4EDE6, gray for the all-finishers bar); checked at 390 and 1200 px with Playwright: no horizontal overflow, no overlapping labels, nothing cut off (first render had the 50% gridline running through two value labels and crowded axis ticks at 390 px; ticks cut to 0, 50, 100 and labels given a background).

Cover choice: 59.5 min (Dong & Li 2026: strong positive splitters finished 59.5 min slower than even pacers, mean 216.9 min). Other candidates: 13.2 min within the 3:30 to 4:30 group; 26.6% vs 1.5% wall rate after a fast start (already the cover-style stat of article 03's figure 2).

## Studies cited (8), found 8 of 8

All live in the studies table (published = true), matched by URL on Jan 1, 2027. No studies were added to the site this run.

| Study | Link used | Site slug |
|---|---|---|
| Deaner et al. 2015 | doi 10.1249/MSS.0000000000000432 | deaner-2015 |
| Santos-Lozano et al. 2014 | doi 10.1055/s-0034-1367048 | santos-lozano-2014 |
| Sha et al. 2024 | doi 10.1016/j.heliyon.2024.e36760 | sha-2024 |
| Dong & Li 2026 | doi 10.1371/journal.pone.0352808 | dong-li-2026 |
| Smyth 2021 | doi 10.1371/journal.pone.0251513 | smyth-2021 |
| Ramos-Campo et al. 2026 (abstract only, said in the text) | doi 10.1007/s40279-025-02367-3 | ramos-campo-2026 |
| Staunton et al. 2026 (funded by City of Östersund and Mid Sweden University; no ties) | doi 10.1002/ejsc.70302 | staunton-2026 |
| von Känel-Cordoba et al. 2026 | doi 10.1371/journal.pone.0352506 | von-kanel-cordoba-2026 |

No library row lists industry funding or commercial ties for these 8 studies, so none is named.

Left out or softened on purpose:
- Dong & Li: the comparison group for the 1.5% wall rate is written as "the others", since the library row says only "vs 1.5%". The 0.2% vs 85.4% wall rates by pattern are left out here (already in article 03).
- Staunton: only the 70% VO2max condition is quoted (the 55% numbers, 65.2% to 68.1% HR and −7.28% speed, left out for length).
- Ramos-Campo: no effect sizes (none recorded in the library row).
- Berndsen, Lawlor & Smyth 2020 not cited (library row on hold).
- Tsutsumi 2026 (IRONMAN run decline) and Anderson 2026 (critical speed) considered and left out: they don't answer the even-splits question directly.
- Ultra: no library study tests pacing in ultras; the article says so.
- "Our take" (even effort, first half no faster than goal pace, a second half within a few percent of the first is a good day) is labeled as our opinion.

## Carousel idea (research blog, 7 slides, Pacing)

1. Hook: "Should you run even splits in a marathon? Close to even is the safest plan for most runners."
2. Most runners slow: men ran the second half 15.6% slower, women 11.7% (14 US marathons, 91,929 performances).
3. Boston split patterns (78,912 finishers): 47.9% even, 31.9% mild positive, 12.2% strong positive, 8.0% variable. Strong positive splitters finished 59.5 min slower than even pacers.
4. Faster finishers paced more evenly: 82.0% of sub-3:00 runners, 44.4% of 3:30 to 4:30, 19.6% over 4:30. (Figure 1 reuses well.)
5. The fast start: starting more than 5% faster than your average pace was linked to hitting the wall 26.6% of the time, against 1.5% of the others.
6. The limits: race data, links not proof; no imposed pacing plan beat self-pacing in lab time trials (Ramos-Campo 2026).
7. Our take + CTA: even effort, first 10 km no faster than goal pace. Full article on raceproof.ai.

Reel idea: "The first 10 km decides it" (animated, 15 to 20 s): two runners' pace lines, one flat, one starting 5% fast then collapsing; "26.6% hit the wall vs 1.5%" (Boston, 78,912 finishers); close "Goal-pace work opens 10 weeks out."

## Full English text

<!-- title -->
Should I run even splits in a marathon?

<!-- answer -->
Close to even is the safest plan for most runners. In 78,912 Boston Marathon finishers, runners who started more than 5% faster than their average pace hit the wall 26.6% of the time, against 1.5% of the others, and strong positive splitters finished 59.5 minutes slower than even pacers. That is race data, not a trial, and in lab studies no set pacing plan beat athletes pacing themselves.

<!-- body -->
## What do most marathoners actually do?

They slow down. [Deaner et al. 2015](https://doi.org/10.1249/MSS.0000000000000432) looked at 91,929 performances in 14 US marathons in 2011. On average, men ran the second half 15.6% slower than the first and women 11.7% slower. In 190,228 New York City Marathon finishers from 2006 to 2011, [Santos-Lozano et al. 2014](https://doi.org/10.1055/s-0034-1367048) found that everyone slowed through the race.

A review of marathon pacing studies, [Sha et al. 2024](https://doi.org/10.1016/j.heliyon.2024.e36760), sorts pacing into three types: positive (slower second half), negative (faster second half) and even. It found that pace changes through a race, with sex and distance having the largest effects. It is a descriptive review and doesn't pool any performance numbers.

## Do even pacers finish faster?

In race data, yes, by a wide margin. [Dong & Li 2026](https://doi.org/10.1371/journal.pone.0352808) sorted the split times of 78,912 Boston finishers (2015 to 2017) into patterns: 47.9% ran even, 31.9% a mild positive split, 12.2% a strong positive split and 8.0% a variable pace. Even pacers averaged 216.9 minutes. Strong positive splitters were 59.5 minutes slower.

Faster runners paced more evenly. Even pacing described 82.0% of runners under 3:00, 44.4% of those finishing in 3:30 to 4:30 and 19.6% of those over 4:30. Within the 3:30 to 4:30 group, even pacers were 13.2 minutes faster than strong positive splitters (d = 0.86), so the gap shows up even among runners with similar finish times.

<!-- fig:fig1-even-by-finish -->

Santos-Lozano found the same pattern in New York. The top runners varied their 5 km split speed the least: 7.8% for men and 6.6% for women, against 8.3 to 14.4% for less successful runners.

All of this is observational. Even pacing may be a sign of fitness and good preparation rather than the cause of a faster time. Dong & Li only had Boston qualifiers on one net-downhill course, with no training or weather data, and New York is a hilly course.

## What does a fast start cost?

In Dong & Li, starting more than 5% faster than your average pace was linked to hitting the wall (slowing more than 20% at the end) 26.6% of the time, against 1.5% of the other runners. [Smyth 2021](https://doi.org/10.1371/journal.pone.0251513), with more than 4 million race records, found the wall cost about 31.50 minutes for men and 33.20 for women against a recent best. Our [article on hitting the wall](https://raceproof.ai/blog/avoid-hitting-the-wall-marathon) covers that side in detail.

Deaner found that women had 1.46 times the odds of keeping pace (slowing under 10%) and 0.36 times the odds of marked slowing (30% or more). Slower finishers slowed more, especially men. More racing experience went with less slowing, but didn't remove the difference between men and women.

<!-- fig:fig2-slowing -->

## Should you follow a strict pacing plan?

Not necessarily. A network meta-analysis of experimental studies, [Ramos-Campo et al. 2026](https://doi.org/10.1007/s40279-025-02367-3), compared imposed fast starts, even pacing and slow starts with athletes choosing their own pace. No imposed strategy was consistently better than self-pacing. Slow starts that went on too long were linked to worse performance. Most of these were lab time trials of about 1.5 minutes to 4 hours, with few close to marathon length, and we have read only the abstract.

Even pace and even effort also drift apart. In a randomized crossover lab study, [Staunton et al. 2026](https://doi.org/10.1002/ejsc.70302), 12 well-trained runners ran 90 minutes on a treadmill. At a fixed speed at 70% of VO2max, heart rate rose from 75.8% to 83.8% of maximum. Held to a fixed heart rate instead, speed was 5.83% lower than the fixed-speed run by 90 minutes. One session per condition, cool room, no race.

<!-- fig:fig3-drift -->

## What it means for your race

**Marathon.** Aim for a first 10 km at your goal pace, not faster. On a hilly course or a hot day your splits will move with the terrain and the weather, so judge evenness by effort on the hills. Heat changes the goal itself: see [how much heat slows your marathon](https://raceproof.ai/blog/how-much-heat-slows-marathon).

**Ultra.** No study in our library tested even pacing in ultras. Raceproof scores ultra pacing on goal race effort, not a pace number, because terrain changes speed. Staunton's result suggests that over many hours, holding a pace and holding a heart rate give different answers, so decide in training which one you follow. If you have a heart condition, talk to your doctor before using heart rate limits.

**Triathlon.** A review of 70.3 studies, [von Känel-Cordoba et al. 2026](https://doi.org/10.1371/journal.pone.0352506), reported bike speed falling 1.14 km/h in the second half, and run speed falling 0.37 km/h for pros and 0.6 km/h for amateurs. Conservative bike pacing that spares glycogen was linked to a better final run. Mostly observational studies.

**When to start.** Goal-pace work counts from 10 weeks out, through race week. These are general guidelines. [See your own timeline: try the demo](https://raceproof.ai/demo).

## Our take

*This is our opinion, not a study finding.* Plan an even effort, with a first half no faster than your goal pace. A small slowdown late is normal, so a second half within a few percent of the first is a good day, not a failure. The pace to hold is one you have already run for long stretches in training, not one a calculator gave you. If you feel great at halfway, that is the time to speed up, not the first 10 km.

<!-- faq -->
### Is a negative split better than even pacing?
No study in our library shows that for recreational marathoners. Sha et al. describe negative splits as one of three pacing types, and Ramos-Campo et al. found slow starts that lasted too long were linked to worse performance.

### How much slowing is normal in a marathon?
On average, men ran the second half 15.6% slower and women 11.7% slower in 14 US marathons. Deaner et al. counted slowing under 10% as keeping pace ([Deaner et al. 2015](https://doi.org/10.1249/MSS.0000000000000432)).

### Should I bank time early?
The race data say no. Starting more than 5% faster than your average pace was linked to hitting the wall 26.6% of the time, against 1.5% of the others ([Dong & Li 2026](https://doi.org/10.1371/journal.pone.0352808)).

### Should I pace by heart rate or by pace?
They drift apart on long runs. In a 90-minute lab run, fixed pace let heart rate climb, and fixed heart rate made pace fall ([Staunton et al. 2026](https://doi.org/10.1002/ejsc.70302)). Practice the one you will race with.

<!-- cta -->
**See where you stand for your race.** [Try the demo](https://raceproof.ai/demo)
