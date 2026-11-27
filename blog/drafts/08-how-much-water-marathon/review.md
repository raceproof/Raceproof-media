# Blog draft 08: How much water should I drink during a marathon?

Status: Draft for Jonathan's review. Nothing publishes without his OK.

| Field | English | Spanish |
|---|---|---|
| Slug | how-much-water-marathon | (same) |
| Title | How much water should I drink during a marathon? (48) | ¿Cuánta agua tomar en un maratón? (33) |
| SEO title | How much water to drink in a marathon: the research (51) | Cuánta agua tomar en un maratón: qué dice la ciencia (52) |
| Meta description | No study sets one amount. What research says on drinking to thirst, the 2% rule, what elite marathoners drink and the risk of drinking too much. (144) | Ningún estudio fija una cantidad. Qué dice la ciencia sobre tomar según la sed, la regla del 2%, lo que toman los élite y el riesgo de tomar de más. (148) |
| Cover | 13%: "of Boston Marathon runners tested finished with low blood sodium" (Hydration) | 13%: "de corredores evaluados en Boston terminó con el sodio bajo" |
| Planned dates | Publish Tue Dec 1, 2026; carousel Thu Dec 3, 2026 | |

Why this question: #8 in the ranked table and the highest one without an article (#1 to #3, #6 and #7 published; #5 sweat rate drafted Nov 6 and still shown as waiting for review in the queue; #4 marathon taper marked "write last"). The table rated library coverage "Moderate", but the library now has 11 rows that answer it, including 3 tagged "blog Q8" (Goulet 2011, Almond 2005, Beis 2012).

Words: 1,181 English (title to CTA, counting FAQs). Spanish written separately; every number identical in text and figures (checked by build.py). 3 figures in Hydration sky blue (#2E9FD8, tint #E3F2FA, gray for reference bars); checked at 390 and 1200 px with Playwright: no horizontal overflow, no overlapping labels, nothing cut off.

Cover choice: 13% (Almond 2005). 8.8% body weight lost by elite winners was the other candidate, but it's an estimate from 10 elite men and invites copying.

Studies cited (11). Links are exactly the ones on the Research library rows. raceproof.ai/research could not be checked this run (the page fetch needed a permission no one was there to grant, and the workspace can't reach the site), so "live" comes from earlier published articles whose Studies cited lists showed every study.

| Study | Link used | Site slug (guess) | Live on /research |
|---|---|---|---|
| Sawka et al. 2007 (ACSM fluid stand) | doi 10.1249/mss.0b013e31802ca597 | sawka-2007 | Not confirmed (only cited in draft 05). May need importing |
| Barnes et al. 2019 | doi 10.1080/02640414.2019.1633159 | barnes-2019 | Not confirmed (draft 05). May need importing |
| Hew-Butler et al. 2015 | doi 10.1097/JSM.0000000000000221 | hew-butler-2015 | Not confirmed (draft 05). May need importing |
| Beis et al. 2012 | doi 10.1097/JSM.0b013e31824a55d7 | beis-2012 | Not confirmed; never cited before. Likely needs importing |
| Goulet 2011 | doi 10.1136/bjsm.2010.077966 | goulet-2011 | Not confirmed; never cited before. Likely needs importing |
| Zhang et al. 2026 | doi 10.3389/fnut.2026.1968824 | zhang-2026 | Not confirmed (draft 05). May need importing |
| Almond et al. 2005 | doi 10.1056/NEJMoa043901 | almond-2005 | Not confirmed (draft 05). May need importing |
| Hoffman & Stuempfle 2015 | doi 10.1249/MSS.0000000000000599 | hoffman-stuempfle-2015 | Not confirmed (draft 05). May need importing |
| von Känel-Cordoba et al. 2026 | doi 10.1371/journal.pone.0352506 | von-kanel-cordoba-2026 | Yes (articles 01, 03, 04) |
| McCubbin et al. 2020 | doi 10.1123/ijsnem.2019-0300 | mccubbin-2020 | Not confirmed; never cited before. Likely needs importing |
| McDonald et al. 2026 | doi 10.1249/MSS.0000000000004190 | mcdonald-2026 | Yes (article 04) |

Before importing, open the admin Blog tab: if it shows fewer than "found 11 of 11", import the missing ones first. If draft 05 (sweat rate) has been published with all 9 of its studies showing, six of the rows above are already live.

Related links: /blog/carbs-per-hour-marathon (live) and /blog/how-to-calculate-sweat-rate (only works once draft 05 is published; if 05 isn't going out first, delete that sentence in "When to start", EN and ES).

Left out or softened on purpose:
- No ml per hour target anywhere: the table's watch-out says no study gives one. The only per-hour amount is the elite estimate (Beis) and our own 50 to 80% example, labeled "our example, not a study number".
- Barnes 2019: Gatorade Sports Science Institute (PepsiCo) tie named, per the brief. No other cited row lists industry funding or ties.
- Sawka 2007: "dates from 2007, and the 2% line is debated for long races", as in the row's limits.
- Beis 2012: drinking rate and weight loss called estimates; the range (0.03 to 1.09 L/h) is left out of the text for length; the 6.6 to 11.7% range is in the figure.
- Goulet 2011: the "+2.4% vs drinking above thirst" result (p = 0.40, not significant) and the author's "up to 4%" view are left out; limits (39 cyclists, about 1.5 h, no heat illness) are in.
- Zhang 2026: time-to-exhaustion result (34.1%, prediction interval crosses zero) and time trial result left out; very low certainty stated.
- Almond 2005: BMI extremes and the "not linked" list (sex, drink type, NSAIDs) left out for length. All Almond links written as links, not causes.
- von Känel-Cordoba 2026: the row gives fluid loss as 0.98 L and 0.75 L without a time unit, so the article doesn't add one.
- McCubbin 2020: abstract has no numbers, so none are quoted.
- Doctor line in the Marathon section (heart, kidney, medication).
- Not used: Wang 2026 cold-drink pre-cooling (added to the library today, so certainly not on /research yet), Klous 2020, Keefe 2026, Del Coso 2016 and Baker 2017 (fit, but the article was at length and they belong to the sweat rate and sodium questions).

Draft 05 note: its English "Why weigh yourself?" section links "[ College of Sports Medicine position stand ...]": the word "American" is missing. Worth fixing before it's imported.

---

# Research blog carousel (cut from the article)

7 slides, 1080 x 1350, Research posts format, Hydration sky blue. Numbers only from the article; imperial first on slides.
1. Hook: "How much water in a marathon? No study gives one number. Drink to thirst, and never more than you sweat." Small: Hew-Butler et al. 2015.
2. Boston 2002: 13% of 488 runners tested finished with low blood sodium (Almond et al. 2005, observational).
3. Linked to it: gaining weight during the race, finishing over 4:00, drinking more than 101 oz (3 L), drinking at every mile.
4. The fastest drink less: elite winners drank about 19 oz (0.55 L) an hour and lost an estimated 8.8% of body weight. Don't copy it (Beis et al. 2012, 10 men).
5. About 2% weight loss didn't change power in cycling time trials (Goulet 2011, 39 people). Drinking to thirst beat drinking less by 5.2%.
6. Western States 100: 6.6% of finishers had low sodium, and 93.9% used sodium supplements. The authors point to overdrinking (Hoffman & Stuempfle 2015).
7. Our take: learn your sweat rate, plan to replace about 50 to 80% of it, thirst as your guide. CTA "Full article on raceproof.ai". Small logo.

Caption: "How much water should you drink in a marathon? No study gives one number. / At Boston 2002, 13% of runners tested finished with low blood sodium, and gaining weight in the race was linked to it. / Full article: raceproof.ai/blog/how-much-water-marathon (link in bio)." Hashtags: #raceproof #marathontraining #sweatrate #marathonrunner #raceprep

# Reel idea

"Finish lighter, not heavier." 15 to 20 s animated, light surface, Hydration sky blue (#2E9FD8). Opens fully drawn on a scale icon and "Boston 2002: 13% finished with low blood sodium" with the big number. Beat 2: "Gained weight in the race? Linked to it." Beat 3: elite winners, about 19 oz (0.55 L) an hour, an estimated 8.8% lighter at the finish, with "Don't copy it." Beat 4: "Plan for less than you sweat. Drink to thirst." Last beat: the adaptation timeline with the Hydration row ("Measure now, re-test in race-like heat"). Ends on the standard end card (raceproof-endcard-en.mp4 / -es.mp4).

---

# Full English text

<!-- title -->
How much water should I drink during a marathon?

<!-- answer -->
No study gives one right amount, because sweat rates differ so much from runner to runner. The research points to drinking to thirst and never drinking more than you sweat: at the 2002 Boston Marathon, 13% of runners tested finished with low blood sodium, and gaining weight during the race was one of the factors linked to it. Losing a little weight is normal, and the fastest marathoners drank about 0.55 L (about 19 oz) an hour.

<!-- body -->
## Is there a set amount to drink?

No. The [American College of Sports Medicine position stand (Sawka et al. 2007)](https://doi.org/10.1249/mss.0b013e31802ca597) says the goal of drinking during exercise is to avoid losing more than 2% of body weight and to avoid large changes in electrolytes. It also says sweat rates and sweat sodium vary widely, so a drinking plan has to be individual. It dates from 2007, and the 2% line is debated for long races.

How wide is the spread? In testing data from 1,303 athletes, [Barnes et al. 2019](https://doi.org/10.1080/02640414.2019.1633159) found endurance athletes sweated 1.28 ± 0.57 L an hour on average. A fixed number of cups would be too much for some runners and too little for others. All of the authors work at the Gatorade Sports Science Institute (PepsiCo, which sells sports drinks).

The [hyponatremia consensus (Hew-Butler et al. 2015)](https://doi.org/10.1097/JSM.0000000000000221), written by 17 experts, puts it simply: the safest individual strategy before, during and after exercise is to drink when thirsty.

## How much do the fastest marathoners drink?

Less than you might think. [Beis et al. 2012](https://doi.org/10.1097/JSM.0b013e31824a55d7) looked back at 10 elite men (9 winners, 1 runner-up) in 13 major city marathons, run in about 15.3°C (about 60°F) on average. They finished in 2:06:31 on average and spent only 25.5 seconds drinking in the whole race, an estimated 0.55 L an hour. They lost an estimated 8.8% of body weight, and the one runner who was weighed, the 2009 Dubai winner, lost 9.8%.

These are 10 elite men running about 2 hours 6 minutes, and the intake and most weight losses are estimates. Don't copy it. It shows the best runners don't replace all their sweat.

<!-- fig:fig2-weight-loss -->

## Does losing 2% of your weight slow you down?

In short cycling tests, it didn't. A meta-analysis of 5 studies with 39 people, [Goulet 2011](https://doi.org/10.1136/bjsm.2010.077966), compared time trials after losing 2.20% of body weight with time trials while staying fully hydrated. Power output was the same (+0.06%, p = 0.94). Drinking to thirst beat drinking less than thirst by 5.2%. All the trials were cycling at about 26.0°C (about 79°F) for about 86 minutes, so they don't cover marathons, ultras or heat illness risk.

A newer meta-analysis of randomized trials, [Zhang et al. 2026](https://doi.org/10.3389/fnut.2026.1968824), found drinking during efforts of an hour or more lowered core temperature by 0.38°C and heart rate by 6.82 beats a minute against little or no fluid. A planned drinking schedule cut body weight loss by 1.47 percentage points against drinking to thirst, but performance changed by 0.7%, with a range from minus 4.4% to plus 6.2%. The certainty was rated very low, across 24 studies and 225 people.

## What happens if you drink too much?

Your blood sodium can drop too low, which is called hyponatremia. The [consensus statement](https://doi.org/10.1097/JSM.0000000000000221) says it mainly comes from drinking more than you lose in sweat.

At the 2002 Boston Marathon, [Almond et al. 2005](https://doi.org/10.1056/NEJMoa043901) took blood from 488 runners at the finish. 13% had low blood sodium and 0.6% had critically low levels. It was linked to gaining weight during the race (odds ratio 4.2) and to finishing in over 4:00 against under 3:30 (odds ratio 7.4). Drinking more than 3 L (about 101 oz) and drinking at every mile were also linked to it. It's an observational study of one race, so these are links, not proof.

<!-- fig:fig1-boston-risk -->

## What it means for your race

**Marathon.** Plan for less than you sweat, and never finish heavier than you started. Take extra care if you expect to finish in over 4 hours, the group with more risk in Boston. If you have a heart or kidney condition, or take medication that affects fluid or sodium, talk to your doctor before you set a drinking plan.

**Ultra.** At the Western States 100, [Hoffman & Stuempfle 2015](https://doi.org/10.1249/MSS.0000000000000599) found low blood sodium in 6.6% of finishers, and 93.9% of finishers used sodium supplements. None of the finishers with low sodium had lost more than 4.3% of body weight. The authors point to overdrinking, not too little salt. It's observational data from one race.

<!-- fig:fig3-western-states -->

**Triathlon.** A systematic review of IRONMAN 70.3 research, [von Känel-Cordoba et al. 2026](https://doi.org/10.1371/journal.pone.0352506), reports fluid losses of 0.98 L in pros and 0.75 L in recreational athletes, and these weren't linked to race time. The numbers come from single studies, not a pooled result. In hot races, the [Sports Dietitians Australia position statement (McCubbin et al. 2020)](https://doi.org/10.1123/ijsnem.2019-0300) says to base your fluid plan on your measured fluid balance, gut tolerance and thirst, and to plan it together with your fuel.

**When to start.** Measure your sweat rate now, then re-test in race-like heat within the heat window, 6 to 2 weeks before your race, because heat training raises sweat rate ([McDonald et al. 2026](https://doi.org/10.1249/MSS.0000000000004190)). Our guide on [how to calculate your sweat rate](https://raceproof.ai/blog/how-to-calculate-sweat-rate) shows the two weigh-ins. These are general guidelines. [See your own timeline: try the demo](https://raceproof.ai/demo).

## Our take

*This is our opinion, not a study finding.* Learn your sweat rate, then plan to replace part of it, not all of it. Raceproof's drinking plans aim for about 50 to 80% of sweat loss, with thirst as your guide and the plan as a ceiling you don't force. If you sweat 1 L an hour, that's 0.5 to 0.8 L an hour (our example, not a study number). Practice that amount in your long runs, with the same bottles or cups you'll use on race day.

<!-- faq -->
### Should I drink at every aid station?
Not by default. In Boston, drinking at every mile was linked to low blood sodium ([Almond et al. 2005](https://doi.org/10.1056/NEJMoa043901)). Drink when you're thirsty and stay inside your plan.

### Do I need to drink more in the heat?
Probably, because heat training raises your sweat rate. After 8 days of heat training, whole-body sweat rate rose 0.23 to 0.42 L an hour in 22 trained cyclists ([McDonald et al. 2026](https://doi.org/10.1249/MSS.0000000000004190)). Re-check your sweat rate after a heat block.

### Is it bad to finish lighter than I started?
A little weight loss is normal. Elite marathon winners lost an estimated 8.8% ([Beis et al. 2012](https://doi.org/10.1097/JSM.0b013e31824a55d7)), and about 2% didn't change cycling time trial power ([Goulet 2011](https://doi.org/10.1136/bjsm.2010.077966)). Finishing heavier is the warning sign.

### Do cold drinks help in the heat?
They can. The [Sports Dietitians Australia position statement](https://doi.org/10.1123/ijsnem.2019-0300) says cold or icy drinks can help before and during exercise in the heat. It gives no amounts. Your carbs count too: see our article on [carbs per hour in a marathon](https://raceproof.ai/blog/carbs-per-hour-marathon).

<!-- cta -->
**See where you stand for your race.** [Try the demo](https://raceproof.ai/demo)
