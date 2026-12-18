# Blog draft 11: Why do I get stomach problems in ultras?

Status: Published by the blog writer on 2026-12-18. Live at https://raceproof.ai/blog/stomach-problems-ultramarathon.

| Field | English | Spanish |
|---|---|---|
| Slug | stomach-problems-ultramarathon | (same) |
| Title | Why do I get stomach problems in ultras? (40) | ¿Por qué tengo problemas de estómago en un ultra? (49) |
| SEO title | Stomach problems in ultras: what the research says (50) | Problemas de estómago en ultras: qué dice la ciencia (52) |
| Meta description | 96% of Western States runners had a gut symptom, mostly mild. Why the gut struggles in ultras, why nausea ends races and what heat does. (136) | El 96% de los corredores de la Western States tuvo algún síntoma digestivo. Por qué sufre el estómago en un ultra y qué papel juegan las náuseas. (145) |
| Cover | 96%: "of Western States 100 runners had at least one gut symptom" (Gut) | 96%: "de los corredores de la Western States tuvo algún síntoma digestivo" |
| Dates | Page date Tue Dec 22, 2026; carousel Thu Dec 24, 2026 (planned, see content queue) | |

Why this question: #11 in the ranked table, the highest one without an article (#1 to #3 and #5 to #10 are published; #4 marathon taper is marked "write last"). This run first revised articles 01 and 09 in the repo for the two studies the research scan flagged with "updates_article" (Ravikanti 2026, Meixner & Sperlich 2026); those can't be pushed to the live posts by this task, see their review.md files. The library tags Costa 2017 (review), de Oliveira 2014 and Arribalzaga 2021 as "blog Q11", and the table lists Stuempfle 2015, Mauvieux 2026 and Mougin 2026 as main studies.

Words: about 1,199 English (title to FAQs, headings and markers excluded). Spanish written separately; every number identical in text and figures (checked by build.py). 3 figures in Gut blue (#1F5FAF, tint #D6E2F1, gray for comparison bars); checked at 390 and 1200 px with Playwright: no horizontal overflow, no overlapping labels, nothing cut off (axis ticks thinned after the first render crowded at 390 px).

Cover choice: 96% (Stuempfle & Hoffman 2015). The label says "at least one gut symptom" so it doesn't read as 96% with serious problems; the article says so too. Other candidates: 35.6% of dropouts (already in article 10's figure), adjusted OR 7.04 (hard to read on a cover).

Studies cited (10), all live on /research before publishing: found 10 of 10. study_slugs use the URL exactly as stored in the studies table.

| Study | Link | Site slug |
|---|---|---|
| Stuempfle & Hoffman 2015 | https://doi.org/10.1080/02640414.2015.1012104 | stuempfle-hoffman-2015 |
| Arribalzaga et al. 2021 | https://doi.org/10.3390/ijerph18115737 | arribalzaga-2021 |
| de Oliveira, Burini & Jeukendrup 2014 | https://doi.org/10.1007/s40279-014-0153-2 | de-oliveira-2014 |
| Mauvieux et al. 2026 | https://doi.org/10.3390/nu18071033 | mauvieux-2026 |
| Costa et al. 2017 (review) | https://doi.org/10.1111/apt.14157 | costa-2017b |
| Mougin et al. 2026 (Western States survey) | https://www.sciencedirect.com/science/article/pii/S1440244026002318 | mougin-2026 |
| Podlogar et al. 2026 | https://doi.org/10.1113/JP289304 | podlogar-2026 |
| Ravikanti et al. 2026 | https://doi.org/10.1152/japplphysiol.90517.2026 | ravikanti-2026 |
| Costa et al. 2017 (gut training trial) | https://doi.org/10.1139/apnm-2016-0453 | costa-2017a |
| Martinez et al. 2025 | https://doi.org/10.1123/ijsnem.2024-0145 | martinez-2025 |

Studies added to the site this run: none (all 10 were already live).

Related links (all published): /blog/how-to-train-your-gut, /blog/carbs-per-hour-ultramarathon, /blog/carbs-per-hour-marathon.

Left out or softened on purpose:
- Stuempfle 2015: the 96.0% is always paired with "mostly mild" and "any symptom at any level". The other 9 symptoms and per-segment detail left out.
- Mauvieux 2026: written as "adjusted odds ratio 7.04", not "7 times more likely".
- Costa 2017 review and de Oliveira 2014: no pooled numbers; both flagged as read from the abstract. de Oliveira's 30 to 50% comes from earlier studies (cut for length; the row says so).
- Mougin 2026: one race, self-reported; the drop in post-race responses (106 to 66) not spelled out for length.
- Podlogar 2026: glucose only, low-intensity cycling, dry heat, and the fuelsync tie named; the authors' point that the drop isn't from gut absorption is stated, so heat is not presented as a proven cause of stomach symptoms. °F conversions are ours. Confidence limits shown as whiskers in figure 3, from the library row.
- Ravikanti 2026: disclosures not seen; Science in Sport's site says it ran the study (both named). Oxidation and oxygen cost numbers left out here (in article 01's revision).
- Viribay 2020 (3 of 26 DNFs for gut problems) and Tiollier 2026 left out for length.
- Triathlon: no library study tests gut symptoms in triathlon; the paragraph uses Mauvieux's 6 h link (mixed sports) and gives practice advice only.
- Doctor line after the race sections (severe or lasting symptoms, repeated vomiting, blood in stool, a gut condition).

---

# Research blog carousel (cut from the article)

7 slides, 1080 x 1350, Research posts format, Gut blue. Numbers only from the article.
1. Hook: "96% of Western States runners had a gut symptom. Most were mild. Nausea is the one that ends races." Small: Stuempfle & Hoffman 2015, 272 runners.
2. Finding: the most common were flatulence 65.9%, belching 61.3%, nausea 60.3%; average severity about 1 on 0 to 4.
3. Finding: 35.6% of dropouts named gut symptoms as one reason; 90.5% of them named nausea.
4. Finding: gut symptoms in a race had the strongest link to dropping out (adjusted odds ratio 7.04, 497 athletes, Mauvieux 2026). Gut trouble in training and racing 6 h or more were linked to race gut problems.
5. Finding: why. Past about 2 hours at 60% of VO2max the gut struggles, and heat and running make it worse (Costa 2017 review). In 40°C (104°F) heat the body used about 27% less of the glucose drunk, even after 9 days of acclimation (Podlogar 2026, 17 adults, lab).
6. Our take: "Our opinion, not a study finding. Treat stomach trouble in training as information. Write down what you took, how much, how hot and how hard. Change one thing at a time."
7. CTA: "Full article on raceproof.ai" with raceproof.ai/blog/stomach-problems-ultramarathon.

Reel idea: "96% is not 96% sick" (animated, 15 to 20 s). A big "96%" (any gut symptom, Western States) shrinks to its label "mostly mild", then "35.6% of dropouts blamed their gut" with "nausea" highlighted, closing card "Gut trouble in training is your warning. Start 12 weeks out." Sources on screen.

---

# Full English text

<!-- title -->
Why do I get stomach problems in ultras?

<!-- answer -->
Because hours of running, often in the heat, strain your gut, and an ultra keeps you out there long past the point where that strain starts. At the Western States 100, 96.0% of 272 runners reported at least one gut symptom, mostly mild, but 35.6% of those who dropped out named gut symptoms as one reason, nausea above all. Gut trouble in training is linked to gut trouble on race day, so the fix starts in training.

<!-- body -->
## How common are stomach problems in ultras?

Very common, and mostly mild. In a post-race survey at the Western States 100, [Stuempfle & Hoffman 2015](https://doi.org/10.1080/02640414.2015.1012104) asked 272 runners, 71.0% of the starters, to rate 12 gut symptoms across four parts of the course. 96.0% reported at least one. The most common were flatulence (65.9%), belching (61.3%) and nausea (60.3%), and the average severity was about 1 on a scale of 0 to 4. So the 96% counts any symptom at any level, not 96% of runners in serious trouble.

A systematic review of 8 studies of one-day ultra-trail races ([Arribalzaga et al. 2021](https://doi.org/10.3390/ijerph18115737)) found six that reported gut symptoms in 65 to 82% of runners. Across endurance sport in general, a review by [de Oliveira, Burini & Jeukendrup 2014](https://doi.org/10.1007/s40279-014-0153-2) put it at 30 to 50% of athletes, again mostly mild.

<!-- fig:fig1-symptoms -->

## Which symptoms end races?

Nausea. At Western States, 43.9% of finishers said gut symptoms hurt their performance, and 86.0% of them named nausea. Of the runners who dropped out, 35.6% said gut symptoms were one reason, and 90.5% of those named nausea. Nausea peaked in the hardest, hottest part of the course.

In 497 endurance and ultra-endurance athletes from several sports, [Mauvieux et al. 2026](https://doi.org/10.3390/nu18071033) found gut symptoms during competition were the factor most strongly linked to dropping out (adjusted odds ratio 7.04, 95% CI 4.00 to 12.30). Both are self-reported surveys, so they show links, not causes.

<!-- fig:fig2-race-enders -->

## Why does the gut struggle in long races?

A systematic review, [Costa et al. 2017](https://doi.org/10.1111/apt.14157), describes what happens. The longer and harder you exercise, the more the gut lining is damaged and becomes leaky, the slower the stomach empties and the less you absorb. Heat and running make it worse. Exercise of 2 hours or more at 60% of VO2max appears to be the point where real gut disturbance starts, whatever your fitness. The de Oliveira review adds that less blood flow to the gut during hard exercise, especially when you're dehydrated, is thought to be a main cause. Both reviews were read from their abstracts.

Mauvieux et al. found two things linked to gut problems in races: having gut symptoms in training, and racing 6 hours or more. No single nutrition habit stayed linked once the other factors were taken into account.

## Does heat make it worse?

At the 2025 Western States, run in extreme heat, [Mougin et al. 2026](https://www.sciencedirect.com/science/article/pii/S1440244026002318) surveyed runners before and after the race. 63% of finishers and 38% of those who dropped out reported gut symptoms, most often the slower runners. One race, self-reported.

A lab trial shows that heat also changes what happens to your fuel. In [Podlogar et al. 2026](https://doi.org/10.1113/JP289304), 17 endurance-trained adults rode for 90 minutes at an easy intensity, taking 90 g/h of glucose, at 20°C (68°F) and in dry heat at 40°C (104°F). In the heat, the body used about 27% less of the glucose they drank: 0.37 against 0.51 g a minute. After 9 days of heat acclimation it was still 0.38. The authors link the drop to how the body takes up and uses blood glucose, not to the gut absorbing less. It tested glucose only, on a bike, at an easy pace, and a university news release ties the senior author to a commercial carb test (fuelsync).

<!-- fig:fig3-heat-glucose -->

## Can more carbs cause it?

They can add to it. In a 2026 lab study of 8 highly trained and elite female marathoners, moderate-to-severe gut symptoms showed up at every dose but were highest at 120 g/h ([Ravikanti et al. 2026](https://doi.org/10.1152/japplphysiol.90517.2026); disclosures not yet seen, and Science in Sport's own website says it ran the study).

But eating less isn't the answer. At the hot 2025 Western States, 100% of finishers under 18 hours had a structured carb plan, against 69% of those who finished in 24 to 30 hours (Mougin et al., a survey). Practice helps: in a small lab trial, 2 weeks of taking carbs on runs cut gut symptoms by 60 to 63% ([Costa et al. 2017](https://doi.org/10.1139/apnm-2016-0453), a different paper from the review), and in another, 7 days cut symptom severity by 38% ([Martinez et al. 2025](https://doi.org/10.1123/ijsnem.2024-0145)). More in our article on [how to train your gut](https://raceproof.ai/blog/how-to-train-your-gut).

## What it means for your race

**Ultra.** Expect some symptoms and plan for nausea, the one most linked to dropping out. Practice your race fueling in every long run, at race effort, and in the heat if your race is hot. Targets are in our [ultra fueling article](https://raceproof.ai/blog/carbs-per-hour-ultramarathon).

**Marathon.** If your marathon takes more than 2 hours, you're past the point the review describes. Rehearse your race-day gels or drinks on long runs at goal pace (see [carbs per hour in a marathon](https://raceproof.ai/blog/carbs-per-hour-marathon)).

**Triathlon.** If your race takes 6 hours or more, you're in the range Mauvieux et al. linked to gut problems in races, and the run comes last, on a tired gut. Practice your race fueling on long rides and in brick runs.

If symptoms are severe or don't go away, if you vomit repeatedly or see blood in your stool, or if you have a gut condition, talk to your doctor.

**When to start.** Gut training starts about 12 weeks out, with race-level carbs by 4 to 6 weeks out and race fueling in every long session after that. For a hot race, heat training is best done 6 to 2 weeks out. These are general guidelines. [See your own timeline: try the demo](https://raceproof.ai/demo).

## Our take

*This is our opinion, not a study finding.* Treat stomach trouble in training as information, not bad luck. Write down what you took, how much, how hot it was and how hard you ran, and change one thing at a time. In a hot race, expect your gut to cope with less in the hottest hours, and plan cooling and a steady effort for that stretch.

<!-- faq -->
### Why do I feel nauseous in an ultra?
At Western States, nausea peaked in the hardest, hottest part of the course, and it was the symptom most runners named when gut trouble hurt their race or made them drop out ([Stuempfle & Hoffman 2015](https://doi.org/10.1080/02640414.2015.1012104)).

### Does heat training fix stomach problems in the heat?
Not the fuel side, in one lab trial. After 9 days of heat acclimation, the body still used about 27% less of the glucose it drank at 40°C than at 20°C ([Podlogar et al. 2026](https://doi.org/10.1113/JP289304)). In that trial, acclimation still improved temperature control.

### Can gut training prevent stomach problems?
It can reduce them. In small lab trials, 1 to 2 weeks of practice cut gut symptoms, though none tested an ultra. More in [how to train your gut](https://raceproof.ai/blog/how-to-train-your-gut).

<!-- cta -->
**See where you stand for your race.** [Try the demo](https://raceproof.ai/demo)
