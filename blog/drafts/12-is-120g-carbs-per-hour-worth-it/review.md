# Blog draft 12: Is 120 g of carbs per hour worth it?

Status: Published by the blog writer on 2026-12-25. Live at https://raceproof.ai/blog/is-120g-carbs-per-hour-worth-it.

| Field | English | Spanish |
|---|---|---|
| Slug | is-120g-carbs-per-hour-worth-it | (same) |
| Title | Is 120 g of carbs per hour worth it? (36) | ¿Vale la pena tomar 120 g de carbohidratos por hora? (52) |
| SEO title | Is 120 g of carbs per hour worth it? What studies show (54) | ¿Vale la pena 120 g de carbohidratos por hora? (46) |
| Meta description | Trained athletes used more carbs at 120 g/h, but race times didn't change and gut symptoms peaked. What the studies show and who they tested. (141) | Con 120 g/h, atletas entrenados aprovecharon más carbohidratos, pero el tiempo de carrera no cambió y el estómago sufrió más. Qué dicen los estudios. (149) |
| Cover | 30 g/h: "roughly what went unused at 120 g/h in one study" (Gut) | 30 g/h: "quedaron sin aprovechar con 120 g/h en un estudio (aprox.)" |
| Dates | Page date Tue Dec 29, 2026 (live in the posts table from Dec 25); carousel Thu Dec 31, 2026 or the next free research blog slot | |

Why this question: #12 in the ranked table and the highest one without an article (#1 to #3 and #5 to #11 are published; #4 marathon taper is marked "write last"). The library has 11 rows that answer it, including all four main studies in the table (Ravikanti 2025, Viribay 2020, Norte 2026, Plews 2026) plus Ravikanti 2026, the first female data at 120 g/h.

Words: 1,199 English (title to CTA, counting FAQs). Spanish written separately; every number identical in text and figures (checked by build.py). 3 figures in Gut blue (#1F5FAF, tint #D6E2F1, gray for comparison bars); checked at 390 and 1200 px with Playwright: no horizontal overflow, no overlapping labels, nothing cut off (the 1.31 g/min label ran to the edge at 390 px on the first render; axis widened to 2.5).

Cover choice: 30 g/h (Plews 2026: roughly 30 g/h unoxidised at 120 g/h in one study). Other candidates: 155.9% vs 963.4% CK rise (Viribay) and 266 vs 257 W critical power (Norte).

## Studies cited (11), found 11 of 11

All live in the studies table (published = true), matched by URL on Dec 25. No studies were added to the site this run.

| Study | Link used | Site slug |
|---|---|---|
| Academy of Nutrition and Dietetics, Dietitians of Canada and ACSM 2016 | pubmed 26917108 | academy-nutrition-dietetics-2016 |
| Jeukendrup 2014 (GSSI/PepsiCo tie named) | doi 10.1007/s40279-014-0148-z | jeukendrup-2014 |
| Morton et al. 2026 (Science in Sport and Nduranz ties named) | doi 10.1016/j.tjnut.2026.101442 | morton-2026 |
| Ravikanti et al. 2025 (funded by Science in Sport; critical letter mentioned) | doi 10.1152/japplphysiol.00665.2025 | ravikanti-2025 |
| Ravikanti et al. 2026 (Science in Sport says it ran it; disclosures not seen) | doi 10.1152/japplphysiol.90517.2026 | ravikanti-2026 |
| Podlogar et al. 2022 (Nduranz and other ties named) | doi 10.1007/s00421-022-05019-w | podlogar-2022 |
| Plews et al. 2026 (conflict statements not checked, said in the text) | doi 10.1007/s40279-026-02462-z | plews-2026 |
| Viribay et al. 2020 | doi 10.3390/nu12051367 | viribay-2020 |
| Norte et al. 2026 | doi 10.1111/sms.70326 | norte-2026 |
| Mazza et al. 2026 | doi 10.1249/MSS.0000000000004180 | mazza-2026 |
| Hearris et al. 2022 (Science in Sport affiliation named) | doi 10.1152/japplphysiol.00091.2022 | hearris-2022 |

Left out or softened on purpose:
- Ravikanti 2025 oxygen cost "8.1 per kg per km" left out (unit unclear in the library row); the text says only that running cost less oxygen at 120 than at 60 g/h.
- Viribay: internal load (session-RPE 3805 vs 4692 and 4688 AU) left out, because the same row says RPE didn't differ. Group sizes called "6 or 7 analyzed per group"; the 3 gut dropouts are said to be from unreported groups.
- Plews: the 16-study VO2 result left out (it doesn't answer the question). Efficiency numbers kept as "about" and "roughly", as in the row.
- Podlogar 2026 (heat lowers glucose use by about 27%) was in the first draft and cut for length; it is already in articles 09, 10 and 11.
- "Our take" uses the coach consensus proposal (90 default, 120 cap, 3 sessions at 90, about 10 g/h a week, drop back after moderate symptoms), labeled as our proposal pending coaches.

## Carousel idea (research blog, 7 slides, Gut)

1. Hook: "Is 120 g of carbs an hour worth it? For most age-groupers, not yet."
2. More in, more used: elite men used 1.68 g/min at 120 g/h vs 1.31 at 90 and 0.89 at 60 (hour 2). Women: 1.51, 1.25, 0.81. (Figure 1 reuses well.)
3. Not all of it: roughly 30 g/h went unused at 120 g/h in one study (efficiency about 86% at 90 g/h, about 76% at 120).
4. Late power: critical power 277 W fresh; after 3 h 236 W water, 257 W at 60 g/h, 266 W at 120 g/h. Lab, 16 trained cyclists and triathletes.
5. The race test: elite trail runners at 60, 90 or 120 g/h in a mountain marathon. Race time didn't differ. CK rose 155.9% at 120 g/h vs 963.4% at 90.
6. The cost: gut symptoms were highest at 120 g/h in both marathoner studies. Every 120 g/h study used trained or elite athletes. Science in Sport funded or ran both marathoner studies.
7. Our take + CTA: 90 g/h is the ceiling; above it only after 3 long sessions at 90, about 10 g/h a week, stop at 120. Full article on raceproof.ai.

Reel idea: "30 grams you pay for and don't use" (animated, 15 to 20 s): a 120 g/h bar fills, about 30 g/h of it greys out (roughly unused in one study), then "Race time: no difference" from the one race trial, close "90 first. Build up from 12 weeks out."

## Full English text

<!-- title -->
Is 120 g of carbs per hour worth it?

<!-- answer -->
For most age-groupers, not yet. In lab studies of trained and elite athletes, 120 g/h meant more of the carbs were used and late-exercise power held up better, but the only race trial found no difference in finish time, and gut symptoms peaked at 120 g/h in both studies of marathoners. Up to 90 g/h, built up in training, is still the guideline for races over 2.5 to 3 hours.

<!-- body -->
## Where does the 120 g/h number come from?

The standing guideline, a joint position statement from three professional bodies ([Academy of Nutrition and Dietetics, Dietitians of Canada and ACSM 2016](https://pubmed.ncbi.nlm.nih.gov/26917108/)), says up to 90 g/h for exercise lasting over 2.5 to 3 hours. A review by [Jeukendrup 2014](https://doi.org/10.1007/s40279-014-0148-z) adds that about 90 g/h has to come from a mix of sugars such as glucose plus fructose. Its author was at the Gatorade Sports Science Institute (PepsiCo) at the time.

The newer number comes from a 2026 review, [Morton et al.](https://doi.org/10.1016/j.tjnut.2026.101442), which says the upper limit could rise from 90 to 120 g/h, at least for trained athletes, and that the 120 to 200 g/h some athletes now try isn't supported by research. Several of its authors report ties to Science in Sport and one to Nduranz, both sports nutrition companies.

## Does your body use more of it?

Yes, in trained athletes. [Ravikanti et al. 2025](https://doi.org/10.1152/japplphysiol.00665.2025) had 8 elite male marathoners run 2 hours on a treadmill three times, taking 60, 90 or 120 g/h. In the second hour they used 1.68 g a minute of the drink's carbs at 120 g/h, against 1.31 at 90 and 0.89 at 60, and running cost less oxygen at 120 than at 60 g/h. [Ravikanti et al. 2026](https://doi.org/10.1152/japplphysiol.90517.2026) found the same pattern in 8 highly trained and elite women: 1.51, 1.25 and 0.81 g a minute, with oxygen cost 1.5% lower than at 90 g/h and 2.1% lower than at 60.

<!-- fig:fig1-oxidation -->

In 11 highly trained male cyclists, [Podlogar et al. 2022](https://doi.org/10.1007/s00421-022-05019-w) found 120 g/h raised use of the drink to 1.51 g a minute, from 1.29 at 90 g/h, but use of the body's own carb stores didn't change.

Not all of it gets used. An expert review, [Plews et al. 2026](https://doi.org/10.1007/s40279-026-02462-z), points to one study where efficiency fell from about 86% at 90 g/h to about 76% at 120 g/h, leaving roughly 30 g/h unused. Across studies, use at 120 g/h ranged from about 78 to 114 g/h. Its conflict of interest and funding statements haven't been checked yet.

## Does it make you faster?

Not shown in a race. The only race trial, [Viribay et al. 2020](https://doi.org/10.3390/nu12051367), randomized elite male trail runners, all gut trained, to 60, 90 or 120 g/h in a mountain marathon, with 6 or 7 analyzed per group. Race time didn't differ. A marker of muscle damage (CK) rose 155.9% by the next day at 120 g/h, against 963.4% at 90 and 976.2% at 60. Small groups, one cool race.

In the lab, more carbs held late power better. In a randomized crossover trial, [Norte et al. 2026](https://doi.org/10.1111/sms.70326), 16 trained cyclists and triathletes (15 men) rode 3 hours, then did a short all-out test. Critical power was 277 W fresh, and after the ride 236 W with water, 257 W with 60 g/h and 266 W with 120 g/h. In [Mazza et al. 2026](https://doi.org/10.1249/MSS.0000000000004180), 15 trained men lost 9.3% of their time trial power after 4 hours at 60 g/h, against 6.4% at 100 g/h. Neither measured race time.

<!-- fig:fig2-critical-power -->

Plews et al. conclude that benefits above 90 g/h haven't been shown consistently, and that recommending it to amateurs is premature.

## What does it cost your gut?

In both marathoner studies, moderate or severe gut symptoms showed up at every dose and were highest at 120 g/h: nausea, fullness and cramps in the men, and nausea, regurgitation, fullness, cramps and gas in the women. In Viribay's race, 6 of 26 runners didn't finish, 3 of them because of gut problems (the paper doesn't say which groups). On the other side, 9 trained men cycling for 3 hours reported minimal gut distress at 120 g/h, from drinks, gels or chews alike ([Hearris et al. 2022](https://doi.org/10.1152/japplphysiol.00091.2022)).

Every 120 g/h study here used trained or elite athletes, mostly men. Science in Sport funded the male marathoner study and its website says it ran the female one, whose disclosures we haven't seen. A letter in the same journal questions the male study's methods. A Hearris co-author lists a Science in Sport affiliation, and Podlogar 2022 authors report ties to Nduranz and others.

<!-- fig:fig3-tradeoff -->

## What it means for your race

**Marathon.** The 120 g/h marathoner studies tested elite runners in the lab. For most marathoners, the guideline is the target: our [marathon carbs article](https://raceproof.ai/blog/carbs-per-hour-marathon) sets it by finish time.

**Ultra.** The race trial was a mountain marathon, so the muscle damage result may matter on hilly courses, but nobody has tested 120 g/h across a full ultra. See [carbs per hour in an ultra](https://raceproof.ai/blog/carbs-per-hour-ultramarathon).

**Triathlon.** Most of the lab data at 100 to 120 g/h comes from cyclists, so the long ride is where it's closest to tested. No study here tested a whole triathlon.

If you have diabetes, a gut condition or another health condition, talk to your doctor before changing how you fuel.

**When to start.** Gut training starts about 12 weeks out, with race-level carbs by 4 to 6 weeks out and race fueling in every long session after that. These are general guidelines. [See your own timeline: try the demo](https://raceproof.ai/demo).

## Our take

*This is our opinion, not a study finding.* Treat 90 g/h as the ceiling and 120 g/h as an opt-in for long, high-output races. Go above 90 only once 90 has felt fine in 3 long sessions, add about 10 g/h a week, drop back 10 g/h after any session with moderate gut symptoms, and stop at 120. Those steps are our proposal, not tested anywhere, and our coaches still have to confirm them. More on building up in [how to train your gut](https://raceproof.ai/blog/how-to-train-your-gut).

<!-- faq -->
### Can my gut absorb 120 g of carbs an hour?
Trained athletes used more at 120 g/h than at 90, but not all of it: in one study about 30 g/h went unused ([Plews et al. 2026](https://doi.org/10.1007/s40279-026-02462-z)). No study in our library tested 120 g/h in recreational athletes.

### Do I need fructose to go above 90 g/h?
The 120 g/h studies that report their carb mix used glucose or maltodextrin plus fructose. Plews et al. report average use of about 88 g/h with a 1:0.8 to 1:1 mix against about 65 g/h with 2:1 blends.

### Are gels or drinks better at 120 g/h?
In 9 trained cyclists, the body used carbs from drinks, gels and chews about equally ([Hearris et al. 2022](https://doi.org/10.1152/japplphysiol.00091.2022)). Pick what you can carry and stomach, and practice it.

### Has 120 g/h been tested in women?
Once, in 8 highly trained and elite female marathoners in the lab, with the same results as in men: more carbs used, and the most gut symptoms at 120 g/h ([Ravikanti et al. 2026](https://doi.org/10.1152/japplphysiol.90517.2026)).

<!-- cta -->
**See where you stand for your race.** [Try the demo](https://raceproof.ai/demo)

