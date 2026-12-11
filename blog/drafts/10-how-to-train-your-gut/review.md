# Blog draft 10: How do I train my gut for race fueling?

Status: Draft for Jonathan's review. Nothing publishes without his OK.

| Field | English | Spanish |
|---|---|---|
| Slug | how-to-train-your-gut | (same) |
| Title | How do I train my gut for race fueling? (39) | ¿Cómo entrenar el estómago para comer en carrera? (49) |
| SEO title | How to train your gut for race fueling: the research (52) | Cómo entrenar el estómago para comer en carrera (47) |
| Meta description | Two weeks of practice cut gut symptoms 60 to 63% in lab trials. What gut training studies show, how fast it works and when to start. (132) | Dos semanas de práctica bajaron los síntomas digestivos 60 a 63% en laboratorio. Qué dicen los estudios y cuándo empezar a entrenar el estómago. (144) |
| Cover | 38%: "lower gut symptom severity after 7 days of eating during exercise" (Gut) | 38%: "menos síntomas digestivos tras 7 días comiendo al entrenar" |
| Planned dates | Publish Tue Dec 15, 2026; carousel Thu Dec 17, 2026 | |

Why this question: #10 in the ranked table and the highest one without an article (#1 to #3 and #5 to #9 have articles or drafts; #4 marathon taper is marked "write last"). The library has 5 rows tagged "blog Q10" or listed as its main studies (Costa 2017, Miall 2018, Cox 2010, Martinez 2025, Mauvieux 2026), plus King 2022 as a counterweight.

Words: about 1,195 English (title to CTA, counting FAQs). Spanish written separately; every number identical in text and figures (checked by build.py). 3 figures in Gut blue (#1F5FAF, tint #D6E2F1, gray for comparison bars); checked at 390 and 1200 px with Playwright: no horizontal overflow, no overlapping labels, nothing cut off.

Cover choice: 38% (Martinez 2025, carb group, 7 days). Chosen over 60 to 63% (Costa 2017, already the gut training stat in article 01 and its carousel) because "one week" is the more surprising part. Other candidate: adjusted OR 7.04 (Mauvieux 2026), harder to read on a cover.

Studies cited (11). Links are exactly the ones on the Research library rows. raceproof.ai/research could not be checked this run (the page fetch needed a permission no one was there to grant), so "live" comes from earlier published articles whose CSVs cite the study.

| Study | Link used | Site slug (guess) | Live on /research |
|---|---|---|---|
| Costa et al. 2017 (gut training trial) | doi 10.1139/apnm-2016-0453 | costa-2017 | Yes (articles 01, 03) |
| Miall et al. 2018 | doi 10.1111/sms.12912 | miall-2018 | Yes (article 01) |
| Martinez et al. 2025 | doi 10.1123/ijsnem.2024-0145 | martinez-2025 | Not confirmed; never cited before. Likely needs importing |
| Cox et al. 2010 | doi 10.1152/japplphysiol.00950.2009 | cox-2010 | Not confirmed; never cited before. Likely needs importing |
| King et al. 2022 | doi 10.3390/nu14091929 | king-2022 | Not confirmed; never cited before. Likely needs importing |
| Mauvieux et al. 2026 | doi 10.3390/nu18071033 | mauvieux-2026 | Yes (article 07) |
| Stuempfle & Hoffman 2015 | doi 10.1080/02640414.2015.1012104 | stuempfle-2015 | Yes (article 07) |
| Jeukendrup 2014 | doi 10.1007/s40279-014-0148-z | jeukendrup-2014 | Yes (articles 01, 07) |
| Morton et al. 2026 | doi 10.1016/j.tjnut.2026.101442 | morton-2026 | Yes (articles 01, 04, 07) |
| Mougin et al. 2026 (Western States survey) | sciencedirect pii S1440244026002318 | mougin-2026 | Yes (articles 02, 03, 06, 07, 09) |
| Podlogar et al. 2026 | doi 10.1113/JP289304 | podlogar-2026 | Yes (queue: live since Nov 22) |

Before importing, open the admin Blog tab: if it shows fewer than "found 11 of 11", import the missing ones first (Martinez 2025, Cox 2010, King 2022). Martinez is central (the cover stat). If you'd rather not import Cox or King, tell me and I'll cut those paragraphs.

Related links (all published): /blog/carbs-per-hour-marathon, /blog/carbs-per-hour-ultramarathon.

Left out or softened on purpose:
- Costa 2017: blood glucose (7.2 vs 6.1 vs 6.2 mmol/L) and breath hydrogen by group left out for length; the challenge dose is given as "30 g every 20 minutes", as in the row, not converted to g/h.
- Martinez 2025: upper gut symptom drops (26% and 40%) and the fat group's distance (11.08 to 11.51 km) left out for length. The library row's p values not quoted.
- Cox 2010: citrate synthase result left out. "About 6%" performance gain in both groups kept, as written.
- King 2022: "3 times the carb intake" and the 39 s and 36 s gains as in the row; funding (Alliance for Potato Research and Education) named. Weight loss as a possible confounder cut for length; the hard training camp kept.
- Mauvieux 2026: written as "adjusted odds ratio 7.04", not "7 times more likely", to avoid rounding or misreading odds as risk.
- Podlogar 2026: the °F conversions (104°F, 68°F) are ours. Commercial tie (fuelsync) named. Glucose-only limit not spelled out.
- Jeukendrup 2014 (Gatorade Sports Science Institute, PepsiCo) and Morton 2026 (Science in Sport ties) both named.
- Not used: Plews 2026 (conflict statement still unchecked), de Oliveira 2014 and Costa 2017 review (not confirmed live; would make 5 to import), Ravikanti 2025 and Viribay 2020 (covered in articles 01 and 07).
- No library study tests gut training in triathlon; the Triathlon paragraph says so and gives practice advice only.
- Doctor lines: Marathon section (diabetes, ongoing gut problems, other conditions) and the last FAQ.

Open question this touches (no change made): "Carbs above 90 g/h for age-groupers". Our take states the proposed rule (90 g/h ceiling unless it felt fine in 3 long sessions) and labels it as proposed and untested in age-groupers. If you change the rule before publishing, update that sentence in EN and ES.

---

# Research blog carousel (cut from the article)

7 slides, 1080 x 1350, Research posts format, Gut blue. Numbers only from the article.
1. Hook: "Can you train your gut? Yes, and in small trials it took 1 to 2 weeks." Small: Costa 2017, Miall 2018, Martinez 2025.
2. Finding: 2 weeks of taking carbs on runs cut gut symptoms 60% (gel-discs) and 63% (food). 25 runners. Costa et al. 2017.
3. Finding: 7 days of eating during daily exercise cut symptom severity 38% at 87 g/h (27% with a fat supplement). 44 athletes. Martinez et al. 2025.
4. Finding: less unabsorbed carb. Breath hydrogen peak 13 to 6 ppm after 2 weeks at 90 g/h; placebo 11 to 10. 18 runners. Miall et al. 2018.
5. Finding: why it matters. Gut symptoms in a race had the strongest link to dropping out (adjusted odds ratio 7.04, 497 athletes, Mauvieux 2026); 35.6% of Western States dropouts named gut symptoms (Stuempfle & Hoffman 2015).
6. Our take: "Our opinion, not a study finding. Every long session is a fueling rehearsal: same products, same timing, same amount. Start 12 weeks out."
7. CTA: "Full article on raceproof.ai" with raceproof.ai/blog/how-to-train-your-gut.

Reel idea: "Your gut is trainable" (animated, 15 to 20 s). A symptom bar shrinks in two steps, "Day 1" to "Day 7: 38% lower" (Martinez 2025), then a second bar "2 weeks: 60 to 63% lower" (Costa 2017), closing card "Practice race fueling on every long run. Start 12 weeks out." Sources on screen.

---

# Full English text

<!-- title -->
How do I train my gut for race fueling?

<!-- answer -->
Practice your race fueling in training, and your gut adapts within weeks. In small lab trials, 2 weeks of taking carbs on runs cut gut symptoms by 60 to 63%, and 7 days of eating during daily exercise cut symptom severity by 38% at 87 g of carbs an hour. No study has set one exact protocol, but they point the same way: rehearse what you plan to take on race day.

<!-- body -->
## Does gut training actually work?

In small trials, yes. In [Costa et al. 2017](https://doi.org/10.1139/apnm-2016-0453), 25 endurance runners ran 2 hours taking 30 g of carbs every 20 minutes, then a 1-hour distance test. They repeated it after 2 weeks of training with carb gel-discs, carb food or a placebo. Gut symptoms fell 60% with the gel-discs and 63% with food, more than with placebo. Distance in the test rose 5.2% and 4.3%, while the placebo group's fell 2.1%.

[Miall et al. 2018](https://doi.org/10.1111/sms.12912) ran a blinded version with 18 runners: daily 1-hour runs at 60% of VO2max for 2 weeks, taking 90 g/h of carbs or a placebo. Only the carb group had fewer gut symptoms and less nausea. Breath hydrogen, a sign that carbs weren't absorbed, fell from a peak of 13 to 6 ppm, against 11 to 10 ppm on placebo. Their distance in the effort bout rose from 11.7 to 12.3 km.

<!-- fig:fig1-hydrogen -->

Both are small trials from one lab, not races.

## How fast does the gut adapt?

In these trials, within 1 to 2 weeks. [Martinez et al. 2025](https://doi.org/10.1123/ijsnem.2024-0145) tested 44 endurance athletes, 9 of them women, in a randomized controlled trial. The challenge was a 2-hour run with a carb gel every 20 minutes (87 g/h), then a 1-hour distance test. After 7 days of daily 1-hour exercise with a carb or a fat supplement every 20 minutes, total gut symptom severity at 87 g/h fell 38% in the carb group and 27% in the fat group. Practice helped with either kind of food. It was a lab study, with nothing tested above 87 g/h.

<!-- fig:fig2-symptoms -->

The body's use of the carbs also changes. In [Cox et al. 2010](https://doi.org/10.1152/japplphysiol.00950.2009), 16 trained cyclists and triathletes trained daily for 28 days on high or energy-matched low carbs. In the high-carb group, the amount of drunk glucose the body used in 100 minutes of steady cycling rose from 54.6 to 63.6 g; the low-carb group didn't change. Only 8 per group.

## Will a trained gut make you faster?

Not always. In Cox et al., cycling performance improved about 6% in both groups, with no difference between them. [King et al. 2022](https://doi.org/10.3390/nu14091929) gave elite race walkers and highly trained runners 2 weeks of a high-carb diet and gut training, then 90 g/h during exercise. The 18 runners showed no major difference in gut symptoms despite 3 times the carb intake, and both groups improved about the same: 39 s on the control plan, 36 s on the high-carb plan. The race walkers on the high-carb plan had more gut symptoms in the second half of their 26 km walk. Groups were small, a hard training camp may have hidden differences, and the Alliance for Potato Research and Education funded it.

So gut training makes fuel easier to take and use. Whether it makes you faster on its own isn't settled.

## Why does it matter on race day?

In 497 endurance and ultra athletes, [Mauvieux et al. 2026](https://doi.org/10.3390/nu18071033) found gut symptoms during competition were the factor most strongly linked to dropping out (adjusted odds ratio 7.04, 95% CI 4.00 to 12.30). Gut symptoms in training were linked to gut problems in races. At the Western States 100, 35.6% of runners who dropped out said gut symptoms were one reason ([Stuempfle & Hoffman 2015](https://doi.org/10.1080/02640414.2015.1012104)). Both are self-reported surveys: links, not causes.

<!-- fig:fig3-race-day -->

What you practice matters too. A single type of carb can be used at up to about 60 g/h; about 90 g/h for very long events needs a mix such as glucose plus fructose ([Jeukendrup 2014](https://doi.org/10.1007/s40279-014-0148-z), written while the author was at the Gatorade Sports Science Institute, part of PepsiCo). A 2026 review says the ceiling could rise to 120 g/h for trained athletes ([Morton et al. 2026](https://doi.org/10.1016/j.tjnut.2026.101442), several authors tied to Science in Sport).

## What it means for your race

**Marathon.** Your finish time sets your target (see [carbs per hour in a marathon](https://raceproof.ai/blog/carbs-per-hour-marathon)). Take your race-day gels or drinks in long runs and goal-pace sessions, on your race timing. If you have diabetes, ongoing gut problems or another medical condition, talk to your doctor before changing how you fuel.

**Ultra.** At the hot 2025 Western States 100, 100% of finishers under 18 hours reported a structured carb plan, against 69% of those finishing in 24 to 30 hours ([Mougin et al. 2026](https://www.sciencedirect.com/science/article/pii/S1440244026002318)), a survey of one race. Heat matters too: in 17 adults on an easy lab ride, the body used about 27% less of the glucose they drank at 40°C (104°F) than at 20°C (68°F), even after 9 days of heat acclimation ([Podlogar et al. 2026](https://doi.org/10.1113/JP289304); a university news release ties the senior author to a commercial carb test, fuelsync). More in our [ultra fueling article](https://raceproof.ai/blog/carbs-per-hour-ultramarathon).

**Triathlon.** No library study tests gut training in triathlon itself. Practice your race fueling on long rides and in brick runs, so your gut has tried it on tired legs.

**When to start.** Gut training has its own window: start about 12 weeks out, reach race-level carbs by 4 to 6 weeks out, then use your race fueling in every long session. These are general guidelines. [See your own timeline: try the demo](https://raceproof.ai/demo).

## Our take

*This is our opinion, not a study finding.* Treat every long session as a fueling rehearsal: same products, same timing, same amount. If something upsets your stomach in training, fix it then. Build toward your target in steps. Keep 90 g/h as your ceiling unless it has felt fine in 3 long sessions; going higher is our proposed rule, not something tested in age-groupers.

<!-- faq -->
### How long does it take to train your gut?
In lab trials, 1 to 2 weeks of daily practice cut gut symptoms ([Martinez et al. 2025](https://doi.org/10.1123/ijsnem.2024-0145), [Miall et al. 2018](https://doi.org/10.1111/sms.12912)).

### Can I train my gut with real food instead of gels?
Yes. Gut symptoms fell 63% with carb food and 60% with gel-discs ([Costa et al. 2017](https://doi.org/10.1139/apnm-2016-0453)), and a fat supplement cut symptom severity by 27% ([Martinez et al. 2025](https://doi.org/10.1123/ijsnem.2024-0145)).

### Should I train my gut for 120 g of carbs an hour?
Not by default. A 2026 review says the ceiling could rise from 90 to 120 g/h for trained athletes, and that 120 to 200 g/h is unproven ([Morton et al. 2026](https://doi.org/10.1016/j.tjnut.2026.101442)). Several of its authors have ties to Science in Sport.

### What if my stomach still gets upset on long runs?
Take it as a warning: gut trouble in training is linked to gut trouble in races ([Mauvieux et al. 2026](https://doi.org/10.3390/nu18071033)). Lower the amount and change one thing at a time. If symptoms are severe or don't go away, talk to your doctor.

<!-- cta -->
**See where you stand for your race.** [Try the demo](https://raceproof.ai/demo)
