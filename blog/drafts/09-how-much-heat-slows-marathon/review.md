# Blog draft 09: How much does heat slow down your marathon?

Status: Draft for Jonathan's review. Nothing publishes without his OK.

## Revision Dec 18, 2026 (blog writer)

Added Meixner & Sperlich 2026 (site slug meixner-sperlich-2026, https://doi.org/10.1152/japplphysiol.90261.2026), flagged in the content queue as updating this article. One paragraph in "Is it only temperature, or humidity too?" (EN and ES): 115 editions of the six World Marathon Majors, WBGT the most consistent weather predictor of elite times, predicted performance best at a WBGT of approximately 12.8 to 13.6°C and slower as heat load rose above that range, wind and rain also mattered; elite front-runners only, modeled weather, abstract only. The library row notes the optimum was corrected after acceptance (earlier 13.3 to 13.7°C); the article uses the corrected 12.8 to 13.6°C from the row. Study count now 12 (was 11). English now about 1,274 words (over 1,200 by about 70).

Not live yet: the posts table row can't be updated by the blog writer. To apply it, re-import how-much-heat-slows-marathon.csv in the admin Blog tab (or paste the new paragraph into body_en and body_es and add the DOI to study_slugs). The study is already live on /research.

| Field | English | Spanish |
|---|---|---|
| Slug | how-much-heat-slows-marathon | (same) |
| Title | How much does heat slow down your marathon? (43) | ¿Cuánto te frena el calor en un maratón? (40) |
| SEO title | How much does heat slow a marathon? What studies show (53) | Cuánto frena el calor en un maratón: qué dice la ciencia (56) |
| Meta description | Marathon times slip from mild weather on, and slower runners lose more. What race data and trials show about heat, humidity and pacing. (135) | Los tiempos de maratón empeoran desde el clima templado, y los más lentos pierden más. Qué dicen los estudios sobre calor, humedad y ritmo. (139) |
| Cover | 30.74%: "did not finish the 2007 Chicago Marathon, run at 25°C" (Heat) | 30.74%: "no terminó el Maratón de Chicago 2007, corrido a 25°C" |
| Planned dates | Publish Tue Dec 8, 2026; carousel Thu Dec 10, 2026 | |

Why this question: #9 in the ranked table and the highest one without an article (#1 to #3 and #5 to #8 have articles; #4 marathon taper is marked "write last"). The library has 11 rows that answer it, 3 of them tagged "blog Q9" (El Helou 2012, Vihma 2010) or listed as main studies (Ely 2007, Inoue 2026, Sakamoto 2026).

Words: 1,198 English (title to CTA, counting FAQs). Spanish written separately; every number identical in text and figures (checked by build.py). 3 figures in Heat orange (#B83C0B, tint #FCE7DC, gray for comparison bars); checked at 390 and 1200 px with Playwright: no horizontal overflow, no overlapping labels, nothing cut off (the 12% and 14% axis labels collided at 390 px on the first render; fixed).

Cover choice: 30.74% (El Helou 2012, Chicago 2007 non-finishers at 25°C). The other candidates were 4.5% (Ely, top 3 men at WBGT 20.1 to 25°C) and 19% (Sakamoto, half marathon runners above 40°C core).

Studies cited (11). Links are exactly the ones on the Research library rows. raceproof.ai/research could not be checked this run (the page fetch needed a permission no one was there to grant), so "live" comes from earlier published articles whose Studies cited lists showed every study, and from the queue.

| Study | Link used | Site slug (guess) | Live on /research |
|---|---|---|---|
| Ely et al. 2007 | doi 10.1249/mss.0b013e31802d3aba | ely-2007 | Not confirmed; never cited in a published article. Likely needs importing |
| El Helou et al. 2012 | doi 10.1371/journal.pone.0037407 | el-helou-2012 | Not confirmed; never cited before. Likely needs importing |
| Vihma 2010 | doi 10.1007/s00484-009-0280-x | vihma-2010 | Not confirmed; never cited before. Likely needs importing |
| Inoue et al. 2026 | doi 10.14814/phy2.71096 | inoue-2026 | Not confirmed; never cited before. Likely needs importing |
| Suriano et al. 2026 | doi 10.1080/02640414.2026.2768686 | suriano-2026 | Added to the library today (Dec 4), so almost certainly needs importing |
| Sakamoto et al. 2026 | doi 10.1249/MSS.0000000000004048 | sakamoto-2026 | Not confirmed; never cited before. Likely needs importing |
| Hunter et al. 2026 | doi 10.1111/sms.70394 | hunter-2026 | Not confirmed; never cited before. Likely needs importing |
| Mougin et al. 2026 (Western States survey) | sciencedirect pii S1440244026002318 | mougin-2026 | Yes (articles 02, 03, 06, 07) |
| Podlogar et al. 2026 | doi 10.1113/JP289304 | podlogar-2026 | Yes (queue: live on /research since Nov 22) |
| von Känel-Cordoba et al. 2026 | doi 10.1371/journal.pone.0352506 | von-kanel-cordoba-2026 | Yes (articles 01, 03, 04) |
| Racinais et al. 2015 | doi 10.1136/bjsports-2015-094915 | racinais-2015 | Yes (articles 02, 04, 06) |

Before importing, open the admin Blog tab: if it shows fewer than "found 11 of 11", import the missing ones first (up to 7, all the race-data studies at the core of the article). If you'd rather not import them, the article can't stand without Ely and El Helou; tell me and I'll pick another question.

Related links (all published): /blog/avoid-hitting-the-wall-marathon, /blog/carbs-per-hour-ultramarathon, /blog/heat-acclimation-how-long.

Left out or softened on purpose:
- Ely 2007: read from the abstract only; the slowing figures for the 25th to 300th place finishers aren't in the abstract, so the article says they slowed more without numbers, and that 300th place is still a fast runner. The women's trend is labeled not significant.
- "On a 3:30 marathon, 1% is about 2 minutes" is our arithmetic and labeled as such. The °F conversions (about 41 to 77°F, 86°F, 66°F, about 27°C for 80°F) are ours; no other number is converted.
- El Helou 2012: "each 1°C above the optimum cost 0.03% of speed" (fastest women only) and the ozone note left out; race-level weather limit stated.
- Vihma 2010: solar radiation (r = 0.41 to 0.71) and the non-finisher link (r = 0.72) left out for length.
- Inoue 2026: the line on age, years running and BMI was cut for length; "men only" and "mainly one warm race" kept.
- Suriano 2026: the Chicago vs Berlin 8.7°C and 10.4°C gaps left out (they compare record races between cities, easy to misread); only the dew point finding is used, flagged as elite and abstract only.
- Sakamoto 2026: the highest single values (40.8°C and 41.1°C) and the 10 km figure (9%) left out; "tropical climate" limit kept.
- Hunter 2026: funded by a charitable foundation, no conflicts, so no tie named. "Speed set from each condition's own test" kept so the warm run isn't read as the same pace.
- Podlogar 2026: easy intensity and the commercial tie (senior author's fuelsync carb test, per the university news release) named. Glucose-only limit not spelled out for length.
- No goal-pace adjustment number anywhere: no library study gives one for amateurs.
- Doctor line in the Marathon section (heart condition, past heat illness).
- Not used: Tyler 2016, Daanen 2018, Snape 2026 (covered in article 02), Wang 2026 carb-electrolyte meta-analysis and cold-drink study, Tiollier 2026, Keefe 2026, McDonald 2026 (fit, but the article was at length).

Open question this touches (no change made): the rules doc's "Heat skip threshold" item. The article's Our take states the current rule (heat training low priority under 80°F) and says goal pace still matters there. If you change the rule before publishing, that sentence needs updating in EN and ES.

---

# Research blog carousel (cut from the article)

7 slides, 1080 x 1350, Research posts format, Heat orange. Numbers only from the article; imperial first on slides where a temperature is shown.
1. Hook: "How much does heat slow your marathon? More than you think, and it starts in mild weather." Small: Ely et al. 2007.
2. Finding: top 3 men 1.7% off the course record at WBGT 5.1 to 10°C (41 to 50°F), 4.5% at 20.1 to 25°C (68 to 77°F). 7 US marathons. Observational. (Note: the 50°F and 68°F band edges would be our conversions; keep °C only on the slide if you prefer.)
3. Finding: slower runners lose more. Ely (further back slowed more) and Vihma 2010 (link strongest for the slowest runners, up to 4.7 hours).
4. Finding: best marathon temperatures 3.8 to 9.9°C, from 1,791,972 finishes. Chicago 2007 at 25°C: 30.74% didn't finish. El Helou 2012.
5. Finding: humidity counts. Record marathons had cooler dew points at Berlin, Chicago and London (Suriano 2026); 19% of measured half marathon runners peaked above 40°C (104°F) core at 87% humidity (Sakamoto 2026).
6. Our take: "Our opinion, not a study finding. Check the WBGT or dew point, set goal pace for the day you get, and do heat work 6 to 2 weeks out for a hot race."
7. CTA: "Full article on raceproof.ai" with raceproof.ai/blog/how-much-heat-slows-marathon.

Reel idea: "It starts before it feels hot" (animated, 15 to 20 s). Four WBGT bars grow one by one, 1.7%, 2.5%, 3.3%, 4.5%, with the line "Top marathoners slow as WBGT rises, from 5°C (41°F) up" and a closing card "Slower runners lose more. Check the dew point, not just the temperature." Source on screen: Ely et al. 2007.

---

# Full English text

<!-- title -->
How much does heat slow down your marathon?

<!-- answer -->
More than most runners expect, and it starts in mild weather. Across 7 US marathons, the top 3 men finished 1.7% slower than the course record at a heat index (WBGT) of 5.1 to 10°C and 4.5% slower at 20.1 to 25°C, and runners further back slowed even more. In 1,791,972 finishes at six big-city marathons, the fastest temperatures were 3.8 to 9.9°C, and dropouts climbed as it warmed.

<!-- body -->
## How much slower do marathons get as it warms?

[Ely et al. 2007](https://doi.org/10.1249/mss.0b013e31802d3aba) compared results with race-day weather at 7 marathons, including Boston (36 years), New York (29) and Twin Cities (24). They used WBGT (wet bulb globe temperature), a heat stress measure that adds humidity, sun and wind to air temperature. The top 3 men were 1.7%, 2.5%, 3.3% and 4.5% off the course record as WBGT rose through four bands from 5.1 to 25°C (about 41 to 77°F). For the top 3 women the figures were 3.2%, 3.2%, 3.8% and 5.4%, but that trend wasn't statistically significant.

On a 3:30 marathon, 1% is about 2 minutes. That's our arithmetic, not a study number.

<!-- fig:fig1-ely-wbgt -->

The biggest dataset agrees on direction. [El Helou et al. 2012](https://doi.org/10.1371/journal.pone.0037407) analyzed 1,791,972 finishes in 60 races in Paris, London, Berlin, Boston, Chicago and New York from 2001 to 2010. Speed and temperature followed a curve, with the best temperatures between 3.8 and 9.9°C depending on level. Both studies are observational, so they show links, not proof, and El Helou used race-level weather averaged over 4 hours, not each runner's conditions. Dropouts rose with temperature: in Chicago in 2007, at 25°C, 30.74% didn't finish.

## Who slows the most?

Slower runners. In Ely's data, the 25th, 50th, 100th and 300th place finishers slowed more than the leaders as WBGT rose. The paper's abstract doesn't give their exact figures, and 300th place is still a fast runner, not a typical amateur.

[Vihma 2010](https://doi.org/10.1007/s00484-009-0280-x) found the same at the Stockholm Marathon from 1980 to 2008. Air temperature had the strongest link with slower-than-trend times (r = 0.66 to 0.73), highest for the slowest runners, up to 4.7 hours. Warm weather affected women less than men. It's one race with year-level data.

In 1938 male recreational runners at three Japanese marathons, race temperature on its own explained about 11% of the spread in finish times ([Inoue et al. 2026](https://doi.org/10.14814/phy2.71096)). Men only, and the heat effect comes mainly from one warm race.

## Is it only temperature, or humidity too?

Humidity matters. [Suriano et al. 2026](https://doi.org/10.1080/02640414.2026.2768686) looked at 33 years of weather at the Berlin, Chicago and London Marathons. At all three, dew points were significantly cooler in world record races than in other years. It's about elite records, read from the abstract only.

In a hot, humid half marathon (27.2°C, WBGT 26.0°C, 87% humidity), [Sakamoto et al. 2026](https://doi.org/10.1249/MSS.0000000000004048) recorded core temperature in recreational runners. In the 21 km race, 19% of those measured peaked above 40°C. Faster running and a higher starting core temperature were each linked to a higher peak. These runners lived in a tropical climate, and it's one race.

<!-- fig:fig2-heat-risk -->

## Why does the cost grow late in the race?

A controlled lab trial gives a clue. In [Hunter et al. 2026](https://doi.org/10.1111/sms.70394), 10 trained runners who weren't used to heat ran 90 minutes at 30°C (86°F) and at 19°C (66°F), both at 40% humidity, at a speed set from each condition's own test. From minute 15 to 90, running economy worsened 5.4% in the warm run vs 1.7% in the cool one, and speed in the final test fell 12.1% vs 6.8%. Even at rest, speed at the first threshold was about 7% lower in the warm. It's a small lab study with dry heat.

<!-- fig:fig3-late-race -->

## What it means for your race

**Marathon.** Look at the forecast WBGT or dew point, not only the air temperature, and set your goal pace for the day you get. Hold back early: our article on [hitting the wall](https://raceproof.ai/blog/avoid-hitting-the-wall-marathon) shows how a fast start is linked to late collapse. If you have a heart condition or have had heat illness before, talk to your doctor before racing hard in the heat.

**Ultra.** No library study measures how much heat slows ultra finish times. At the hot 2025 Western States 100, 90% of surveyed runners did heat preparation and 92% planned mid-race cooling ([Mougin et al. 2026](https://www.sciencedirect.com/science/article/pii/S1440244026002318)). In an easy-paced lab ride by 17 adults at 40°C, [Podlogar et al. 2026](https://doi.org/10.1113/JP289304) found the body burned about 27% less of the glucose they drank than at 20°C, and 9 days of heat acclimation didn't change that. A university news release says the senior author launched a commercial carb test, fuelsync. Practice your [ultra fueling](https://raceproof.ai/blog/carbs-per-hour-ultramarathon) in hot sessions.

**Triathlon.** A systematic review of IRONMAN 70.3 research, [von Känel-Cordoba et al. 2026](https://doi.org/10.1371/journal.pone.0352506), reports that speed declined above 25°C and above 70% humidity, with the best running temperature estimated at 5 to 7°C (n = 146,924). Heat-acclimatized athletes lost less, in a group of only 19. These are mostly observational studies.

**When to start.** Heat has its own window: 6 to 2 weeks before your race, building over 10 to 14 days of heat sessions, then keeping some heat to race day. The [Racinais et al. 2015](https://doi.org/10.1136/bjsports-2015-094915) consensus recommends 1 to 2 weeks of repeated exercise in the heat plus a cooling plan. More in [how long heat acclimation takes](https://raceproof.ai/blog/heat-acclimation-how-long). These are general guidelines. [See your own timeline: try the demo](https://raceproof.ai/demo).

## Our take

*This is our opinion, not a study finding.* Heat costs time well before a race feels hot, so don't build your goal pace on a cool-weather long run if the forecast says warm and humid. Raceproof treats heat training as low priority for races with a typical high under 80°F (about 27°C), but goal pace still matters there. For a hot race, do the heat work in the window and start slower than you want to.

<!-- faq -->
### What is the best temperature for running a marathon?
Cool. In 1,791,972 finishes, the best temperatures were 3.8 to 9.9°C depending on level ([El Helou et al. 2012](https://doi.org/10.1371/journal.pone.0037407)). It's observational data from six big-city races.

### Do slower runners lose more time in the heat?
In the data we have, yes. Finishers further back slowed more than the leaders as WBGT rose ([Ely et al. 2007](https://doi.org/10.1249/mss.0b013e31802d3aba)), and in Stockholm the link with temperature was strongest for the slowest runners ([Vihma 2010](https://doi.org/10.1007/s00484-009-0280-x)). Both are observational.

### Is humidity worse than heat?
They work together. World record marathons had cooler dew points than other years at Berlin, Chicago and London ([Suriano et al. 2026](https://doi.org/10.1080/02640414.2026.2768686)), and in 70.3 races speed declined above 70% humidity ([von Känel-Cordoba et al. 2026](https://doi.org/10.1371/journal.pone.0352506)).

### Does heat training stop the slowdown?
It helps, but no study here shows it removes it. Heat-acclimatized 70.3 athletes lost less speed, in a group of 19 ([von Känel-Cordoba et al. 2026](https://doi.org/10.1371/journal.pone.0352506)). Experts recommend 1 to 2 weeks of repeated heat sessions before a hot race ([Racinais et al. 2015](https://doi.org/10.1136/bjsports-2015-094915)).

<!-- cta -->
**See where you stand for your race.** [Try the demo](https://raceproof.ai/demo)
