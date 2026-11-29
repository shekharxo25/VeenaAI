# VeenaAI — Investor Concept Document

The calorie and food tracker built for chronic illness. · Pre-seed, India first, built for global · Nov 24, 2026 · @Shekhar

## TL;DR

VeenaAI is raising a **$500,000 pre-seed** to build the calorie and food tracker for people with chronic illnesses. Mainstream trackers count calories for weight loss; VeenaAI tracks what actually matters for each person's conditions — carbs, sodium, potassium, phosphorus, protein and fluid as well as calories — against budgets set by their own prescriptions and lab reports, and tells them *before* they eat whether a meal fits. It launches in India in February 2027 and is built from day one for the GCC, UK and US. All figures are in US dollars at **₹94 = $1** (rate on 13–18 Nov 2026).

- **The product.** Log a meal by photo, barcode, label, search or restaurant menu, the way people already use calorie apps. Upload prescriptions and lab reports once, and VeenaAI turns them into personal daily budgets for calories and the nutrients each condition cares about. Every meal gets one verdict — **Go ahead, Have less or Skip today** — with the condition that decided it, a safer swap, and an updated day balance.
- **The recipe kitchen.** A separate section of the app, next to the tracker: recipes from Indian regional and world cuisines, each adapted to the person's own conditions, labs and medicines before they see it. A rajma recipe for someone with kidney disease and diabetes comes with the beans soaked and boiled twice, a smaller portion, and millet in place of white rice. Every recipe carries the same verdict and per-condition breakdown as a logged meal, and cooking it logs it in one tap.
- **The problem.** Calorie trackers were built for weight loss. A diabetes, kidney or heart patient needs a tracker that knows potassium, phosphorus, sodium and carbs, knows their latest labs and medicines, and doesn't call a banana “healthy” when their potassium is high. Chronic illness also rarely comes alone: among Indians aged 60+ with one chronic condition, 72–91% have another; 51% of US adults have two or more.
- **Why food tracking is the right wedge.** Food tracking is a proven daily habit and a proven business: MyFitnessPal has 280M+ members and bought the photo-logging app Cal AI (15M downloads, $30M+ annual revenue) in 2026. Calorie counter apps are a \~$2.4B market and diet and nutrition apps \~$5.8B. Nobody owns the chronically ill user.
- **One tracker for many conditions.** Every condition and medicine is recorded from launch, under a universal drug–food safety layer. Full nutrient budgets ship for diabetes and hypertension at the February 2027 launch, kidney disease incl. dialysis in April 2027, and cholesterol, obesity and fatty liver by September 2027, then heart failure, thyroid, gout, PCOS and anaemia (2028), lung disease, gallbladder and cirrhosis (2029) and cancer nutrition (2030).
- **The moat.** Not calorie counting, which is commoditised, but what sits under the log: a deterministic, clinician-signed engine that resolves conflicts between conditions (rules decide; the language model only explains), an Indian cooked-dish nutrient database with potassium, phosphorus and purines, an Indian brand-to-generic medicine map, a family consent graph, a recipe kitchen that adapts Indian home recipes to each person's conditions, and a living evidence library built from clinical guidelines and peer-reviewed studies indexed in PubMed and other medical databases, graded and signed off by specialists. Research found no funded tracker that gives one verdict across several conditions and medicines.
- **The market.** India serviceable market **$1.5B** (of a $10.4B theoretical market); global expansion serviceable market **\~$10.9B** (US adults with 2+ conditions plus GCC diabetes); global theoretical market **\~$36B**.
- **The model.** A free tracker as the funnel, monetised through subscriptions and through partners who pay per member: pharma patient-support programmes, lab chains and dialysis chains first, then insurers and employers; in the US, CMS ACCESS participants paid **$360–$420 per patient** in year one.
- **Pricing.** Plus **$59.99/yr** globally, below MyFitnessPal Premium and Lose It! ($79.99); ₹1,999 ≈ $21/yr in India. Family **$89.99/yr** (≈ $32 in India). Care with a dietitian **$29.99/mo** (≈ $106/yr in India).
- **The numbers (base case).** Revenue **$1.4M (2028) → $12.3M (2030) → $18.2M (2031)**, EBITDA-positive from 2030 (+$0.9M, then +$3.0M in 2031), peak cumulative burn **$2.3M**. The app launches in February 2027, so every year arrives about twelve months sooner than in the earlier plan.
- **The ask and the founder.** $500,000 (first close $300,000 in December 2026) for 12 months, including $150,000 for marketing, advertising and sales: the app goes live in India in February 2027, and the money reaches the seed milestones: false-safe rate under 1%, 30-day retention of 40%+, two paid partner contracts and a registered outcome study. The founder's mother has kidney disease approaching dialysis, alongside diabetes and high blood pressure — and no tracker could tell her whether her lunch was safe. A 45-screen iOS prototype is ready to demo.

## Company snapshot

| Item | VeenaAI |
| --- | --- |
| One-liner | The calorie and food tracker that knows your conditions, medicines and lab reports — and tells you before you eat. |
| Category | Condition-aware calorie and food tracking for chronic illness (consumer + partner-funded) |
| Stage | Pre-seed, pre-product; app live in India in February 2027. Design system, PRD, financial model and a clickable 45-screen iOS prototype exist |
| Users | Adults living with 2+ chronic conditions, and the adult children and spouses who care for them |
| Launch | India (Ahmedabad → Gujarat → metros), public launch Feb 2027; UAE 2028; UK and Saudi Arabia 2029; US 2029 |
| Platforms | iOS and Android app; web for caregivers and clinicians; WhatsApp for reminders and uploads |
| Conditions at launch | Full modules at the February 2027 launch: type 2 diabetes and prediabetes, hypertension. Kidney disease incl. dialysis in April 2027; high cholesterol, obesity and fatty liver by September 2027. Safety layer: every other condition and medicine from day one |
| Core IP | Versioned multi-condition rules engine with a fixed safety order; evidence library from clinical guidelines and peer-reviewed research; Indian cooked-dish nutrient data; brand-to-generic medicine map |
| Revenue model | Freemium consumer subscriptions (Plus, Family, Care) + per-member partner contracts + API licensing |
| Market (India) | TAM $10.4B · SAM $1.5B · 2031 SOM \~$13.8M revenue (India) + \~$4.5M global |
| 2031 base case | Revenue $18.2M, EBITDA +$3.0M (17%), \~264,000 consumer payers + 750,000 partner members in India; breakeven in 2030 |
| Founder | Solo founder (PGDM, MICA Ahmedabad), caregiver to a mother with kidney disease approaching dialysis; recruiting a technical co-founder and a multi-specialty clinical advisory board |

## The problem: one patient, five diet charts

People with chronic illness rarely have one disease. They have a cluster, take several medicines, and receive advice one condition at a time — advice that is often right alone and wrong together.

**Multimorbidity is the norm.**

- In India's LASI survey, 32.1% of adults aged 60+ report two or more of 11 chronic conditions, rising to 42.7% in cities and 43.7% in the richest quintile — VeenaAI's early adopters ([Patel et al., BMC Geriatrics 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9885687/)).
- Of Indians 60+ who have one condition, the share who also have another is 91.0% for heart disease, 89.2% for high cholesterol, 86.2% for thyroid disease, 83.3% for diabetes and 71.7% for hypertension (same source).
- 34.5% of Indian adults 45+ with biomarker data have complex multimorbidity across three or more body systems ([PMC9332385](https://pmc.ncbi.nlm.nih.gov/articles/PMC9332385)).
- In the US, 51.4% of adults (about 130 million) have two or more chronic conditions ([CDC, Preventing Chronic Disease 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12007472/)).

**The base is enormous.** India has 101M adults with diabetes, 136M with prediabetes and 315M with hypertension; 81.2% have some dyslipidaemia ([ICMR-INDIAB](https://theprint.in/health/11-indians-diabetic-36-have-hypertension-says-pan-india-lancet-study-on-lifestyle-diseases/1618233)), 38.9% of urban adults have fatty liver ([Business Standard](https://www.business-standard.com/health/fatty-liver-epidemic-in-india-four-in-10-affected-new-lancet-study-warns-126021000451_1.html)) and about 138M have kidney disease ([GBD 2023](https://www.theweek.in/news/health/2025/11/18/india-ranks-second-globally-in-chronic-kidney-disease-what-the-lancet-study-reveals.html)). Globally: 589M adults with diabetes ([IDF Atlas 11th ed.](https://idf.org/news-and-resources/news/idf-diabetes-atlas-11th-edition/)), 1.4B with hypertension, only about 1 in 5 controlled ([WHO, Sep 2025](https://www.who.int/news/item/23-09-2025-uncontrolled-high-blood-pressure-puts-over-a-billion-people-at-risk)), 788M with kidney disease ([GBD 2023 via AJMC](https://www.ajmc.com/view/global-ckd-burden-nearly-doubles-since-1990-reaching-788-million-adults-worldwide)) and about 1.3B with fatty liver ([AJMC](https://www.ajmc.com/view/fatty-liver-disease-could-affect-1-8-billion-people-by-2050)).

**Single-condition advice breaks in three predictable ways.**

1. **Guidelines conflict.** India's national dietary guidelines tell people to raise potassium with banana, coconut water and dry fruit — right for blood pressure, dangerous for a kidney patient with high potassium on an ARB ([ICMR-NIN 2024](https://www.nin.res.in/dietaryguidelines/pdfjs/locale/DGI24thJune2024fin.pdf)). The same 70 kg person can be told to eat 42 g, 56 g or 84–105 g of protein a day depending on which specialist they ask. Very-low-carbohydrate diets must be avoided on SGLT2 inhibitors ([ADA 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12690188)). No published, validated algorithm for prioritising nutrition across conditions was found.
2. **Medicines multiply the risk.** 33.7% of urban Indians 60+ take five or more daily drugs ([Das et al., Sci Rep 2025](https://link.springer.com/article/10.1038/s41598-024-84627-2)); pooled non-adherence among Indian type 2 diabetes patients is 39.3% ([Health Sci Rep 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12914141/)).
3. **Families carry the cost.** Catastrophic health spending hits 46.7% of Indian households with one chronic disease and 63.3% with several ([BMC HSR 2022](https://doaj.org/article/2578b41dd4644b4e9dda256a42798790)). In the US, poor diets cost about $1.1 trillion a year in care and lost productivity (Tufts Food is Medicine Institute).

**The care system cannot personalise at this scale.** India has roughly 2,600 nephrologists for 100M+ kidney patients. A long-term dialysis patient describes “a preprinted diet chart … with no customisation” ([Indian J Nephrol 2025](https://indianjnephrol.org/nutritional-advice-for-dialysis-patients-a-patients-perspective)). Food decisions happen at restaurants, on delivery apps (85M users) and in supermarkets, where only one in five smartphone users can verify health information online ([Data For India](https://www.dataforindia.com/data-bytes/most-indians-say-they-cannot-verify-if-information-online-is-reliable/)). The adult child managing a parent's care — often in another city or country — has no shared view at all.

**And the food trackers people already use were built for weight loss.** MyFitnessPal (280M+ members), Healthify, Lose It! and photo-logging apps like Cal AI count calories and macros toward a weight goal. They don't read a lab report, don't know that a patient's potassium is 5.2 or that telmisartan raises it, don't track phosphorus or fluid, and grade foods as “healthy” by generic rules — so coconut water and bananas look like good choices to a kidney patient who should limit them. Packaged-food labels rarely list potassium or phosphorus at all, and independent tests found photo apps underestimate meal energy by about a third ([Healio](https://www.healio.com/news/primary-care/20260804/ai-photobased-calorietracking-tools-underestimate-them-by-33)). People with chronic illness are left to track the wrong numbers, or to keep paper diaries and guess.

## The solution: a food tracker that knows your conditions

VeenaAI works like the calorie tracker people already know — log a meal in seconds, watch the day's totals fill up — but every budget comes from the person's own prescriptions and lab reports, every meal is checked against all of their conditions and medicines *before* it is eaten, and the answer is explained in their language.

**The tracking loop: set up → log → check → track → learn.**

| Step | What happens | How it differs from a calorie app |
| --- | --- | --- |
| Set up | Photograph a prescription, upload a lab PDF or import from India's ABHA record. Values and medicines are extracted, shown beside the source and confirmed by the user | Budgets come from your labs and doctor's targets, not from a weight goal |
| Log | Log a meal by photo, barcode, food label, dish search, restaurant-menu screenshot or voice; confirm the portion in household measures (katori, roti, glass) | Indian cooked dishes with potassium, phosphorus, sodium, protein and purines, shown as ranges with confidence |
| Check | Before eating, the rules engine checks the plate against every condition, lab value and medicine and returns Go ahead, Have less or Skip today, the condition that decided it and a swap | A calorie app logs after the fact; VeenaAI answers “can I eat this?” first |
| Track | A daily balance for calories plus the nutrients each condition switches on, with medicines and doses in the same timeline | One diary for the whole person, not one number |
| Learn | New reports update budgets; weekly patterns are shown next to lab trends; questions for the next appointment are prepared; caregivers see what the patient allows | The diary becomes a record a doctor and a family can use |

**What gets tracked, and for whom.** Every user sees calories. Each confirmed condition switches on the nutrients that matter for it, with the daily budget set by the clinician where they have set one, otherwise by a cited guideline default marked “confirm with your doctor”.

| Nutrient tracked | Switched on by | Typical budget source |
| --- | --- | --- |
| Calories, protein, carbs, fat | Everyone; weighted by obesity, diabetes, fatty liver | Weight and activity; ADA 2026; doctor's targets |
| Carbohydrate per meal, added sugar, fibre | Diabetes, prediabetes, PCOS | ADA 2026; HbA1c and glucose trends |
| Sodium | Hypertension, kidney disease, heart failure | Under 2 g a day (KDIGO, ADA) or the clinician's figure |
| Potassium | Kidney disease with high potassium; ARB/ACE or MRA medicines | Serum potassium and the nephrologist's range |
| Phosphorus (incl. phosphate additives) | Kidney disease, dialysis | Serum phosphate and stage |
| Protein by body weight | Kidney disease (cap); cirrhosis and sarcopenia (floor) | KDIGO / KDOQI / EASL, clinician-set where they conflict |
| Fluid | Dialysis, severe heart failure | Clinician-set |
| Saturated fat | High cholesterol, heart disease | LDL and risk tier |
| Purines, alcohol | Gout, fatty liver | ACR 2020; EASL |
| Timing (meal gaps, tea vs iron, levothyroxine) | Thyroid, anaemia, sulfonylurea or insulin users | Medicine labels, confirmed by a pharmacist |

**Worked example (the demo moment).** Shanta, 68, has diabetes, high blood pressure, kidney disease stage 3b, high cholesterol and gout, and takes six medicines. She photographs rajma chawal and confirms the portion in katoris. The verdict: **Have less — keep the rajma, halve the rice.** Decided by diabetes (\~78 g carbohydrate against a \~55 g meal target; HbA1c 7.4%) and kidney health (\~640 mg potassium against a 600 mg per-meal budget; potassium 5.2 on 9 Nov). Blood pressure, cholesterol, gout and medicines all say Go ahead. One tap logs the adjusted plate.

**Beyond food.** The tracker's diary also holds one consolidated medicine schedule across prescribers, label-derived food–timing notes (for example, potassium-chloride “lite” salt with telmisartan), one to three doable daily actions (a 3-minute walk after lunch, an evening BP reading, a steady bedtime), lab-triggered target updates, appointment summaries, a consent-based family view and a green–amber–red escalation path.

**What VeenaAI will never do.** Diagnose a condition, prescribe, change or stop a medicine, suggest a missed-dose double-up, promise disease reversal, treat cuffless or unvalidated wearable readings as clinical values, or present a condition without a live module as fully covered. Urgent symptoms get a solid, non-animated screen that tells the person to call emergency services.

**North-star metric: Weekly Meaningful Health Decisions** — weekly sessions where a user or caregiver checks a food, reviews a medicine note, completes a suggested action or reviews a lab update. Opening the app does not count.

## The recipe kitchen: what to cook, not only what to avoid

The recipe kitchen is a separate section of the app, beside the tracker. The tracker answers "can I eat this?"; the kitchen answers "what should I cook tonight?" for this person, in their own cuisine, with every condition and medicine already applied. It matters most in India: in a 2024 Statista survey, India had the highest share of daily home cooking of the countries covered, at 73% of those in charge of meals ([Statista](https://www.statista.com/chart/amp/35514/global-cooking-habits-home-made-meals-frequency-in-different-countries)). In US national data, cooking dinner at home often was linked to a healthier diet whether or not people were trying to lose weight ([Wolfson & Bleich, Public Health Nutrition](https://www.cambridge.org/core/journals/public-health-nutrition/article/is-cooking-at-home-associated-with-better-diet-quality-or-weightloss-intention/B2C8C168FFA377DD2880A217DB6AF26F)).

**How a recipe is matched to a person.**

1. **Start from a measured base recipe.** Every recipe is stored as grams per ingredient. Nutrients come from the ICMR-NIN Indian Food Composition Tables 2017 (151 nutrients for 528 key foods, raw form) and the open Indian Nutrient Databank, which adds 1,014 common recipes ([IFCT 2017](https://nin.res.in/ebooks/IFCT2017.pdf); [INDB](https://pmc.ncbi.nlm.nih.gov/articles/PMC11277795/)).
2. **Filter by hard-safety rules.** Recipes that break a drug–food or condition rule (potassium salt substitutes with kidney disease, for example) are removed before the person sees them.
3. **Adapt.** The engine changes ingredients, portions and cooking method within the clinician's targets: millet for part of the white rice, half the salt, potatoes and beans cut small and boiled twice to shed potassium. Boiling cubed potatoes cut potassium by about 50% and shredded potatoes by 75%, while soaking alone did not ([J Food Sci 2008](https://pubmed.ncbi.nlm.nih.gov/18576999/)). Starting from cold water removed more potassium from potato, peas and beans ([University of Pisa study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9609927/)).
4. **Score per condition.** Each adapted recipe gets the same Go ahead, Have less or Skip today verdict as a logged meal, the condition that decided it, and its nutrients per serving against the day's budget.
5. **Plan, shop and cook.** Recipes go into the week and a shopping list. Cooking one logs it in one tap, so the kitchen feeds the tracker.

Rules decide quantities and swaps; the language model only writes the method in plain Hindi or English. A dietitian signs off each base recipe and each adaptation rule before it ships.

**Cuisines and what changes.** Two Indian cuisines at the February 2027 launch, six by September, then the cuisines of the next markets.

| Cuisine | When | Example dish | What the kitchen changes for kidney disease, diabetes and high blood pressure |
| --- | --- | --- | --- |
| North Indian | Launch, Feb 2027 | Rajma with roti | Beans soaked, boiled and drained twice; jowar–wheat roti; half the salt |
| South Indian | Launch, Feb 2027 | Vegetable sambar with rice | Vegetables cut small and boiled from cold water; smaller dal portion; part millet rice |
| Gujarati | Apr 2027 | Dhokla | No sugar in the batter or tempering; portion sized to the carb budget |
| Maharashtrian | Apr 2027 | Poha | Potato leached or left out; peanuts measured; lemon instead of extra salt |
| Bengali | Sep 2027 | Macher jhol (fish curry) | Potato double-boiled; fish portion set by the protein target |
| Jain and no onion–garlic | Sep 2027 | Moong dal khichdi | Rice part-swapped for millet; ghee measured; no root vegetables |
| Gulf and diaspora | With the GCC soft launch, 2028 | Chicken machboos | Part-swapped basmati, low-sodium spice mix, dates limited |
| US and European home cooking | With US entry, 2029 | Sheet-pan chicken and vegetables | Lower-potassium vegetables, salt-free seasoning |

The plan is 50 adapted recipes at the February 2027 launch, 150 with the kidney module in April, 300 by September 2027 and 1,000 by the end of 2028.

**What already exists, and the gap.** Condition recipe libraries are proven and popular, but they are static collections filtered by tags.

| Library | What it offers | What it does not do |
| --- | --- | --- |
| [DaVita kidney recipes](https://davita.com/espanol/recipes/) | 1,200+ kidney-friendly recipes, filters for dialysis, non-dialysis and diabetes diets ([DaVita](https://davita.com/?p=22070)) | Adapt a recipe to one person's labs or medicines |
| [National Kidney Foundation recipes](https://kidney.org/recipes) | Recipes tagged by CKD stage, dialysis, transplant and diabetes | Combine more than its tags, or change the recipe |
| [Kidney Care UK Kidney Kitchen](https://kidneycareuk.org/get-support/loving-your-kidneys-loving-your-food) | Recipes approved by kidney dietitians for every CKD stage, with carbs per portion for diabetes | Cover heart, liver or medicine rules, or Indian home cooking |
| [ADA Diabetes Food Hub](https://diabetesfoodhub.org/blog/recipes-help-manage-kidney-disease) | Diabetes recipes, a meal planner, a grocery list, and kidney-friendly tags made with DaVita | Know the person's potassium, protein target or medicines |

None of them takes one family recipe and rewrites it for a person's own conditions, latest labs and medicines. That is the kitchen's job, and it runs on the same engine and Indian dish database as the tracker, so it adds to the moat rather than beside it.

**How it earns.** Free users see the verdict on any recipe and can cook a few each week. Plus opens the full adapted library, the weekly plan and the shopping list. Family plans one meal for the whole household, with each person's portion and swap: the caregiver's core job. Care adds a weekly menu the dietitian builds and signs. Partners such as dialysis chains and pharma support programmes can give the kitchen to their members as part of the per-member fee. Handing the shopping list to a grocery app is a later option and is not in the financial model.

**What it costs and how it is tested.** The kitchen fits inside the $500,000 raise: recipe building sits in the product budget and dietitian review in the clinical budget. In the beta, the kitchen is tested on one number: the share of weekly active users who save or cook a recipe each week, reported alongside Day-30 retention.

## How the engine decides

The language model never decides whether something is safe and never produces a nutrient number: a versioned, clinician-signed rules engine does, and the model only puts its answer into words.

Bro, you already have the investor concept document. I need you to build a very comprehensive, interactive dashboard-style pitch deck for this application: how and why whatever raise (whatever money, whatever funds, and whatever amount we are asking for) is the correct raise for it.

You can refer to every single other slide and pitch deck on the internet and come up with an interactive pitch deck for this product and for this chronic healthcare, chronic disease, chronic illness therapy, and chronic disease management platform.

I want you to give it to me in an interactive dashboard format that I can download later, and also use it for no skills, skill, not to make it look like a generic AI look.&#32;

When two conditions disagree, the engine applies the five steps in order and returns the strictest safe answer, the condition that decided it and each condition's own view. Where approved targets still conflict — for example 42–56 g of protein a day for stage 4 kidney disease against 84–105 g for cirrhosis, for the same 70 kg person — it does not invent a number in between: it shows “Ask first” and asks for a clinician-set target. Contested targets (heart-failure sodium, kidney protein) are stored as clinician-set parameters, never hard-coded. Every rule carries its source guideline, evidence grade, trigger (a lab value or a medicine), an override field and a version number.

## The evidence library: built on medical and nutrition research

Every budget, rule and food value in VeenaAI traces to a published source — clinical guidelines, peer-reviewed studies and official food and medicine data — graded for strength and signed off by a specialist before it reaches a user. This library is what sits under the tracker, and what a calorie app or a general AI assistant does not have.

| Source type | Examples | What it supplies |
| --- | --- | --- |
| Clinical practice guidelines | KDIGO 2024 and KDOQI 2020 (kidney), ADA Standards of Care 2026 (diabetes), ICMR-NIN Dietary Guidelines 2024 (India), ESC/EAS and AHA/ACC (heart, lipids), EASL (liver), ACR 2020 (gout), GOLD (lung), ESPEN (cancer), International PCOS Guideline 2023 | Targets, budgets and hard safety rules |
| Peer-reviewed research databases | PubMed/MEDLINE — more than 35 million citations ([NLM](https://www.nlm.nih.gov/pubs/techbull/nd22/brief/nd22_pubmed_milestone_beta.html)) — PubMed Central, Cochrane Library, Europe PMC and Google Scholar; full texts through publishers and author repositories such as ResearchGate; Embase licensed at seed | Effect sizes, food–drug interactions, Indian-population studies |
| Indian clinical literature | Indian Journal of Nephrology, Indian Journal of Medical Research, JAPI, ICMR-INDIAB, LASI | Indian diets, prevalence and practice |
| Trial registries | ClinicalTrials.gov, Clinical Trials Registry–India (CTRI) | Ongoing evidence; VeenaAI's own studies |
| Food composition data | Indian Food Composition Tables 2017, USDA FoodData Central, UK CoFID (McCance & Widdowson), VeenaAI's cooked-dish table | Every nutrient number the tracker shows |
| Medicine labels | DailyMed (US), Indian approved labels, VeenaAI's brand-to-generic map | Drug–food and timing notes |

**How research becomes a rule.**

1. **Search.** Structured searches for each condition-and-nutrient question (for example, “potassium restriction in kidney disease stages 3–5”), screened PRISMA-style. AI tools help find and summarise papers; people decide what is included.
2. **Grade.** Guidelines first, then systematic reviews and meta-analyses, randomised trials, cohort studies and expert opinion, using GRADE ratings where they exist. The grade is shown to the user.
3. **Encode.** A clinical dietitian turns the evidence into a typed rule — hard ban, budget, floor or timing — recording its source with DOI or PubMed ID, the population studied, the lab value or medicine that triggers it, and a version number.
4. **Sign off.** A specialist adviser approves each rule; a clinical pharmacist approves each drug–food rule.
5. **Test.** Every change re-runs the 1,000-dish × 12-profile benchmark and the 200 hard-safety cases before release.
6. **Keep it living.** Monthly literature alerts on each module's questions; a new guideline triggers a review; versioning means any past verdict can be reproduced from the rules it used.
7. **Show it.** Every verdict has “The research behind this answer” (prototype screen 16): the rules applied, the sources and their evidence type, and a link to read the research.

**Honest limits.** The language model never generates a citation: sources come only from the curated library with verified identifiers. Where research is thin or conflicting — heart-failure sodium, kidney protein, PCOS diets, purine restriction in gout — the app says so and defers to a clinician-set target. The claim is “built on published guidelines and peer-reviewed research”, not “backed by every study” or “clinically proven”, until VeenaAI's own trial reports. The library is a plan to be built: version 1 covers the cardiometabolic core and the Tier-1 drug–food rules, and each new condition module completes its own evidence review before its gate.

**Why it matters to investors.** The library compounds: a versioned, cited map from conditions × nutrients × medicines × Indian foods to rules. It is what regulators such as CDSCO and the FDA ask to see, what doctors check before recommending an app, and what general AI assistants do not publish.

## The umbrella platform: every condition safe from day one, depth added module by module

VeenaAI is a platform for all chronic conditions, but it earns depth one module at a time. The resolution is **whole-person by architecture, cardiometabolic by proof**: every user's conditions and medicines are recorded and safety-checked from launch, while clinical claims, outcome studies and the first sales focus on the cluster that most multimorbid people share.

**Three layers of coverage, shown honestly to the user.**

1. **Universal safety layer (all users, launch).** Allergies, hard drug–food and drug–timing rules, alcohol bans, red-flag escalation — for every condition and medicine, whatever the module status.
2. **Full condition modules.** Numeric targets, nudges, recipes and outcome tracking, each signed off by a specialist.
3. **Unsupported conditions.** Recorded and safety-checked, with a plain note: “We apply general safety rules for COPD; detailed guidance is coming. Check with your doctor.”

| Condition | India prevalence | Key nutrients and labs | Main conflicts | Phase |
| --- | --- | --- | --- | --- |
| Type 2 diabetes, prediabetes | 101M + 136M | Carbohydrate quality, fibre; HbA1c, glucose, CGM | Low-carb vs SGLT2i; protein vs kidney | Launch 2027 |
| Hypertension | 315M; 9.1% controlled | Sodium, potassium; home cuffed BP | Potassium-rich foods and KCl salt vs kidney and ARB/ACE drugs | Launch 2027 |
| High cholesterol | 81.2% any dyslipidaemia | Saturated fat, fibre; LDL, triglycerides | Ketogenic diets raise LDL; statin–grapefruit | Launch 2027 |
| Obesity (incl. GLP-1 users) | 254M general, 351M abdominal | Energy, protein; weight, waist | High protein vs kidney | Launch 2027; GLP-1 companion 2028 |
| Kidney disease incl. dialysis | \~138M; \~175K on dialysis | Protein by stage, K, P, Na, fluid; eGFR, K+, PO4, UACR | Potassium vs BP advice; protein vs diabetes, liver, GLP-1 | Launch 2027 |
| Fatty liver (MASLD) | 38.9% of urban adults | Alcohol, sugary drinks, weight; ALT, FIB-4 | Weight loss vs sarcopenia in elders | Launch 2027 |
| Heart failure, coronary disease | CVD \~55M | Sodium (contested), fluid; daily weight | Fluid vs dialysis; sodium vs malnutrition | H1 2028, with a hospital partner |
| Hypothyroidism | 10.95% of adults (urban) | Levothyroxine timing; TSH | Fibre, soy, calcium and iron timing | Safety layer 2027; module H1 2028 |
| Gout | No reliable figure | Alcohol, meat, seafood; uric acid | Weak case for dal restriction; thiazides; allopurinol in CKD | H1 2028 |
| PCOS | 7.2–19.6% of women 18–40 | Weight, insulin resistance | Overlaps diabetes, fatty liver, thyroid | H2 2028 (women's bundle) |
| Anaemia | 57% of women 15–49 | Iron, vitamin C pairing, tea timing; Hb, ferritin | Tea with iron; B12 on metformin | Safety layer 2027; module H2 2028 |
| COPD and asthma | 55M and 38M | Energy and protein; SpO2 trend | High energy needs vs diabetes goals | 2029 |
| Gallbladder | No reliable figure | Fat tolerance | Overlaps lipid goals | 2029 |
| Cirrhosis | No reliable figure | Energy \~35 kcal/kg, protein 1.2–1.5 g/kg, late snack | Protein vs kidney | 2029, with a hepatology partner |
| Cancer on treatment | 1.56M new cases a year | Energy, protein above 1 g/kg | Adequacy vs weight and kidney limits | 2030, with an oncology partner |

Sources: ICMR-INDIAB, LASI, NFHS-5, GBD 2023, PMNDP and the citations in the Appendix.

**Module gates (no module ships until all three pass).** At least 15% of active users carry the condition; the module passes its false-safe benchmark; a specialist adviser has signed off its rules. Because prescription and lab ingestion record every user's conditions from month one, VeenaAI's own data tells it which module to build next.

**Adjacent later (not in the plan's numbers).** A prevention funnel for people who are not yet diagnosed — gut health, sleep, women's hormonal health and lab-led check-ups — can feed users into the clinical product as their risk rises. It is an option, not a commitment.

## Why now

Five shifts in 2025–26 make a multi-condition decision engine both possible and urgent.

1. **Demand is proven; the hard part is still open.** OpenAI opened ChatGPT Health to all eligible US users in July 2026, free, linked to US medical records ([OpenAI](https://openai.com/index/introducing-chatgpt-health/); [Fortune](https://fortune.com/2026/01/07/openai-launches-chatgpt-health-in-a-push-to-become-a-hub-for-personal-health-data/)). Google's Gemini Health Coach went global in May 2026 at $9.99/month with photo meal logging ([TechCrunch](https://techcrunch.com/2026/05/07/googles-9-99-per-month-ai-health-coach-launches-may-19/)). MyFitnessPal's 2026 purchase of Cal AI (15M downloads, $30M+ revenue in under two years) shows how valuable fast food logging has become. None of them tracks the nutrients a person's conditions require, resolves conflicts between conditions and medicines, reads Indian prescriptions, or knows Indian cooked food.
2. **Buyers are consolidating around multi-condition vendors.** Omada reported Q3 2026 revenue of $91.3M (+34%), 1.1M members and 76% gross margin, and raised FY26 guidance to $344–346M ([Finviz/Omada](https://finviz.com/news/418058/omada-health-beats-consensus-but-misses-the-whisper-as-third-guidance-raise-collides-with-slowing-growth-and-a-cloudier-2027)). In India, PB Health bought Fitterfly and Healthify merged with Berry Street ([Inc42](https://inc42.com/buzz/khosla-ventures-backed-healthify-merges-with-us-based-berry-street/)).
3. **Payers now pay for this bundle.** The US CMS ACCESS model went live in July 2026 for 10 years and pays $360 (early cardio-kidney-metabolic) to $420 (diabetes, kidney disease) per patient in year one, half held back until outcome targets are met ([CMS](https://cms.gov/priorities/innovation/innovation-models/access); [AFS Law](https://www.afslaw.com/perspectives/health-care-counsel-blog/cms-access-model-update-payment-rates-and-performance-targets)). Food-as-medicine capital is flowing: Nourish raised $100M in May 2026 and Fay $50M at a $500M valuation ([Athletech](https://athletechnews.com/nourish-raises-100-million-series-c-funding-round/)).
4. **AI made it cheap; India's rails made it reachable.** A heavy multi-condition user costs about $0.29–$0.49 a month in model inference with routing and caching. India has 958M internet users, 500M+ UPI users and over 93 crore (930M) ABHA health accounts with 104 crore linked records ([News on AIR, Jul 2026](https://newsonair.gov.in/over-104-crore-health-records-linked-to-over-93-crore-abha-accounts-says-govt/)). Semaglutide went off-patent in India in 2026, pushing pharma to compete on patient support.
5. **Rules are crystallising, which rewards building right early.** India's DPDP Rules make most data duties binding in May 2027, exactly at launch ([AZB](https://www.azbpartners.com/bank/update-indias-digital-personal-data-protection-framework-comes-into-effect/)); CDSCO's medical-device software guidance exempts wellness apps but grades decision software; the FDA updated its wellness and decision-support guidance in January 2026 ([Faegre Drinker](https://faegredrinker.com/en/insights/publications/2026/1/key-updates-in-fdas-2026-general-wellness-and-clinical-decision-support-software-guidance)). A company built to these standards from day one gains a compliance lead.

## Customers and the jobs they hire VeenaAI for

The person with the conditions is often not the person who pays. VeenaAI designs the elder and the caregiver experience together, and sells to the institutions that already fund chronic care. These personas are research-grounded hypotheses; the 12-week discovery plan (see Roadmap) exists to test them before production code.

| Persona | Who | Core job | Pays? |
| --- | --- | --- | --- |
| **Multimorbid elder** — Shanta, 68 | 3–5 conditions, 5+ medicines, prefers voice and her own language | “Tell me what I *can* eat today, and why, without the contradictions” | Rarely |
| **Remote caregiver** — Karan, 34 (or an NRI in Dubai, London or New Jersey) | Parents live in another city or country; reads the lab PDFs, orders on delivery apps | “Check this dish before I send it; tell me when Mum's potassium rises or she misses a dose” | Usually; highest willingness to pay |
| **Co-resident caregiver** — Meera, 42 | Cooks for a multigenerational household | “One meal the whole family eats, adapted for Papa's kidneys and Mummy's sugar” | Often decides |
| **Squeezed professional** — Arjun, 48 | Prediabetes, hypertension, high LDL, fatty liver; travels; wears a watch | “Turn my reports into rules I can follow at an airport or a client dinner” | Self or employer |
| **Institutional buyer** | Pharma patient-support head, lab-chain digital head, dialysis medical director, insurer, employer platform; in the US, an ACCESS participant | “Move HbA1c, BP, LDL and admissions for members with several conditions, through one vendor, without new liability” | Per member |

### Jobs, pains and gains (consumer personas)

|  | Multimorbid elder | Remote caregiver | Co-resident caregiver | Squeezed professional |
| --- | --- | --- | --- | --- |
| **Functional jobs** | Choose a meal safe for every condition; know what changed after each report; take the right tablet at the right time | Vet takeaway and grocery orders from afar; follow trends and doses; prepare for doctor visits | Plan one menu for mixed conditions; buy safe packaged food; run the pill schedule | Decide in 10 seconds while eating out; fit small fixes into a packed day |
| **Social jobs** | Eat with family at festivals without being “the sick one” | Be a responsible child despite distance | Be seen as caring properly by family and doctor | Look in control at work dinners |
| **Emotional jobs** | Stop feeling that eating is punishment; less fear of the next report | Less anxiety and guilt | Less guilt and decision fatigue | Feel ahead of the disease, not behind |
| **Top pain (ranked 1)** | Contradictory charts from different specialists | No visibility into what a parent eats or takes | Cooking separate meals | Each app or doctor sees one condition |
| **Pain 2** | Myths that over-restrict (no dal, no fruit) | Can't judge restaurant dishes | Conflicting advice from doctors, relatives, WhatsApp | No time for dietitian visits |
| **Pain 3** | Text-heavy English tools | Lab PDFs are unreadable | Hidden potassium in “lite” salt | Calorie apps ignore labs and medicines |
| **Mistake to prevent** | Extra water to “flush” kidneys; tea with iron; skipping meals on a sulfonylurea | Ordering “healthy” dishes high in sodium | Potassium-chloride salt for a kidney patient | Very-low-carb diet on an SGLT2 inhibitor |
| **Gains sought** | “Yes, but cook it like this” swaps, read aloud; one pill schedule | Alerts, weekly digest, a doctor-ready report | One family thali; a shared grocery list | 10-second verdicts; nudges that fit the calendar |
| **Adoption factor** | Doctor or dialysis centre recommends it; a trusted nurse-like voice | Family plan; consent-based shared view | Free start; WhatsApp; vernacular | Privacy, accuracy, employer or insurer coverage |

**Institutional jobs.** Pharma brands need “beyond the pill” support now that semaglutide is generic in India (the Novo Nordisk × Healthify GLP-1 programme is the template). Lab chains need more than free report explanation (PharmEasy's Swasth.AI already does that). Dialysis chains want better potassium, phosphorus and fluid control without hiring more dietitians. Insurers want verified HbA1c and lipid checks and fewer admissions. For all of them the deciding factors are outcome data, low integration effort and a clean regulatory posture.

**Meet Veena.** The product's guide is Veena, a stylised, parent-aged nurse character in peacock-teal and marigold, modelled on research where middle-aged “virtual nurse” characters were rated 6.7/7 for trust. Guardrails from the same research: she speaks for the evidence (“Your report shows…”), never claims clinical authority, shrinks on Skip verdicts and disappears on urgent screens.

## Market size

India alone is a **$10.4B theoretical market and a $1.5B serviceable one**; the first expansion markets add a **\~$10.9B** serviceable market, inside a global theoretical market of **\~$36B**. Sizing is bottom-up, de-duplicated so no person is counted twice, at ₹94 = $1.

### India, bottom-up

1. **Adult base:** \~887M adults aged 20+ (implied by ICMR-INDIAB counts).
2. **Cardio-renal-metabolic-hepatic union:** hypertension (35.5%) and diabetes plus prediabetes (26.6%) overlap; assuming correlated overlap at 1.5× the independent rate gives 47.9% (425M), plus 3% (27M) for kidney and fatty-liver cases outside them = **\~452M**.
3. **Other covered conditions, net of overlap:** lung disease +23M, hypothyroidism +13M → **\~490M adults (55%)** with at least one covered condition. (Anaemia-, PCOS-, gout- and cancer-only populations are excluded as upside.)

| Layer | Assumption | Users | Annual value |
| --- | --- | --- | --- |
| **TAM** (theoretical) | 490M adults × ₹2,000 ($21.3) a year | 490M | **$10.4B** |
| **SAM** | “India 1” consuming class (130–140M), 70% adults, 55% with a covered condition; blended $29.8 (90% Plus, 10% Care) | 52M | **$1.55B** |
| SAM, already diagnosed | 65% of SAM hold reports and prescriptions | 34M | $1.01B |
| Launch segment | Multimorbid (2+ conditions) half of SAM | 26M | $0.77B |
| Dialysis channel | \~0.3M on dialysis × Care tier ($95.7 net) | 0.3M | $29M |
| **SOM 2031** (bottom-up) | 200K Plus/Family + 20K Care payers + 600K partner-funded members + API | \~820K (1.6% of SAM users) | **\~$11.4M** |

### Global

| Layer | Assumption | Annual value |
| --- | --- | --- |
| **Global TAM** | \~1.8B people (1.4B hypertension + diabetes without hypertension + asthma net of overlap) × $20 | **\~$36B** |
| US serviceable | 130M adults with 2+ conditions ([CDC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12007472/)) × $80 | $10.4B |
| GCC serviceable | 5.3M Saudi + 1.27M UAE adults with diabetes ([IDF MENA](https://international-diabetes-federation.s3.eu-west-1.amazonaws.com/media/uploads/sites/3/2025/08/IDF_Atlas_11_2025_MENA_Factsheet.pdf)) × $80 | $0.53B |
| **Expansion SAM** | US + GCC (UK and diaspora not yet sized) | **\~$10.9B** |
| **Global SOM 2031** | 45K paying users at $55 + 10K US partner members at $120 | **\~$3.7M** |

**The diaspora is a channel, not just a market.** 37.3M overseas Indians, including 9.96M in the GCC, 6.08M in the US and 1.28M in the UK ([MEA, Jan 2026](https://mea.gov.in/population-of-overseas-indians.htm)), pay in dollars, dirhams and pounds to care for parents in India — and carry the product into their own markets.

### Top-down cross-check

| Market | Size | Source |
| --- | --- | --- |
| Calorie counter apps (global) | $2.35B (2025) → $5B (2035) | [WiseGuy Reports](https://www.wiseguyreports.com/reports/calorie-counter-apps-market); Verified Market Research puts 2025 at $2.4B |
| Diet and nutrition apps (global) | $5.76B (2025) → $10.15B (2030), 12% CAGR | [Mordor Intelligence](https://www.mordorintelligence.com/industry-reports/diet-and-nutrition-apps-market) |
| Chronic disease management (global) | $11.28B (2026) → $28.6B (2034), 12.3% CAGR | Fortune Business Insights, Nov 2026 |
| Digital therapeutics (global) | $10.95B (2026) → $35.37B (2031), 26.4% CAGR | MarketsandMarkets |
| Personalised nutrition (global) | $15.79B (2025) → $30.94B (2030) | MarketsandMarkets |
| Digital health (global) | $420.2B (2026) | [Grand View Research](https://grandviewresearch.com/industry-analysis/digital-health-market) |
| Diabetes spend in India | about $109.5 per person with diabetes a year | IDF Atlas 11th ed. |

VeenaAI sits where the first two rows (people already paying to track food) meet the next two (payers funding chronic care). Calorie-tracker revenue proves the habit and the willingness to pay; chronic-care budgets fund the users who need more than a calorie count.

Vendor reports disagree by 2–5×, so the plan leans on the bottom-up numbers. One sobering point drives the strategy: a $21 annual subscription is about a fifth of what an Indian with diabetes spends on the disease each year, so **partner-funded access matters more than mass-market consumer sales in India**, while US and GCC consumers carry dollar pricing.

## Competition and moat

VeenaAI competes in the food-tracking category but for a user the category ignores. Calorie trackers own the logging habit; chronic-care programmes own the patients and the payers; general AI assistants are moving into both. No funded product found reads a person's own prescriptions and labs, tracks the nutrients their conditions require, resolves conflicts across several conditions and medicines, and covers Indian food.

| Player | What it does | Scale / price (USD) | Tracks condition nutrients and resolves conflicts? | Threat |
| --- | --- | --- | --- | --- |
| **Calorie and food trackers** |  |  |  |  |
| MyFitnessPal (+ Cal AI) | Calorie and macro tracking, huge food database; bought photo-logger Cal AI (15M downloads, $30M+ revenue) in 2026 ([TechCrunch](https://techcrunch.com/?p=3098039)) | 280M+ members; Premium $79.99/yr | No: weight and fitness goals | **High** on logging habit; low on chronic care |
| Healthify (+ Berry Street) | AI photo logging, Indian food database, coach Ria; merged with Berry Street Aug 2026 | \~$150M raised, 45M+ users claimed | None found | **High** in India on food recognition |
| Lose It!, Cronometer, FatSecret | Calorie and micronutrient trackers | $59.99–$79.99/yr | Cronometer tracks 80+ nutrients but no labs, medicines or conflict logic | Medium |
| EatSafe (iOS) | Per-condition food warnings, 18+ conditions | $29.99/yr | Separate score per condition, not one verdict; no labs | Low |
| Kidney diet apps (KidneyDiet, CKD+ and similar) | Track potassium, phosphorus, protein for kidney patients | Small | Kidney-only | Low |
| **AI assistants** |  |  |  |  |
| [ChatGPT Health](https://openai.com/index/introducing-chatgpt-health/) | General assistant linked to US records and Apple Health | Free; 230M+ weekly health askers | General reasoning; no rules engine | **High** — sets the free baseline |
| [Google Health Coach](https://techcrunch.com/2026/05/07/googles-9-99-per-month-ai-health-coach-launches-may-19/) | Gemini coach, photo meal logging, record uploads | $9.99/mo; global since May 2026 | Not described | **High** on logging |
| **Chronic-care programmes** |  |  |  |  |
| Omada Health | US multi-condition programmes via employers and payers | Q3 2026 revenue $91.3M, 1.1M members | Programmes per condition | Low in India; template and possible acquirer |
| Sugar.fit, BeatO | Diabetes programmes with CGM or glucometer + coaches | Sugar.fit FY25 revenue $7.1M, loss $4.5M | Diabetes-first | Medium in diabetes |
| PB Health / Fitterfly | Insurer-linked chronic-care network | PB Health $218M; Fitterfly acquired Nov 2025 | Not described | Medium; better as partner or acquirer |
| Nourish, Fay, Virta, Function | US dietitian networks, diabetes reversal, lab panels | Nourish $100M Series C; Function $2.5B valuation | Human-led or lab-led | Low in India; prove payer economics |
| PharmEasy Swasth.AI, Bioscript | Free lab-report explainer; lab report → dish ratings | Free; 50+ downloads | No medicines; no tracking | Medium on lab explanation |

**Positioning map.** On one axis, *tracks calories for weight* → *tracks what your conditions need*; on the other, *generic advice* → *grounded in your own labs and medicines*. MyFitnessPal, Lose It!, Cal AI and Healthify sit in the weight-and-generic corner; Cronometer adds micronutrients but stays generic; kidney apps and EatSafe add a condition but not your labs or several conditions at once; ChatGPT Health and Google read records but don't run a tracker with condition budgets. VeenaAI targets the empty corner: a daily tracker with condition budgets set from the user's own reports.

**What is not a moat:** calorie counting, photo logging and lab explanation — all commoditised, and MyFitnessPal, Google and OpenAI will keep getting better at them. VeenaAI must match them on logging speed and win on everything under the log. **What is a moat, in order of durability:**

1. **Outcome evidence** in multimorbid patients, trial-registered and measured on the biomarkers buyers pay for (HbA1c, BP, LDL, potassium).
2. **Distribution contracts** with concentrated buyers: cardiometabolic pharma, lab chains, dialysis chains, then insurers and integrated networks.
3. **The multi-condition rule base** — versioned, clinician-signed rules, each traced to graded guidelines and peer-reviewed studies in a living evidence library, plus the fixed resolution order; reproducible decisions with a published false-safe rate.
4. **India data assets** — a dietitian-validated cooked-dish nutrient layer (potassium, phosphorus, sodium, protein, purines), an Indian brand-to-generic medicine map, a corrected-extraction corpus of Indian lab reports, and consented longitudinal lab–food–outcome data.
5. **A regulatory dossier and quality system** ready for CDSCO, FDA, SFDA and UKCA routes.
6. **The family graph and the Veena brand** — caregivers, siblings and clinicians linked to one profile create real switching costs and word of mouth.

## Business model and pricing

VeenaAI is **“D2C-led, B2B2C-monetised”**: a free-to-start consumer app acquires and retains users and generates evidence, while partners who already fund chronic care pay per member. Consumer payments matter most in dollar markets; partner contracts matter most in India.

### Why this model wins (scored 1–5, weighted)

| Model | Speed to revenue | CAC efficiency | Revenue per user | Regulatory lightness | Data and evidence | Capital efficiency | Solo-founder fit | Moat | **Weighted score** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Weight | 15% | 15% | 15% | 10% | 10% | 10% | 10% | 15% |  |
| B2C (via app stores) | 4 | 2 | 1 | 4 | 4 | 2 | 4 | 2 | 2.75 |
| D2C (own channel, UPI/Stripe) | 4 | 3 | 2 | 4 | 5 | 3 | 4 | 3 | 3.40 |
| B2B (software to an organisation) | 2 | 3 | 3 | 3 | 2 | 4 | 2 | 3 | 2.75 |
| **B2B2C (organisation pays, members use)** | 3 | 5 | 4 | 3 | 5 | 4 | 3 | 5 | **4.05** |
| B2B2B2C (via a platform or aggregator) | 2 | 4 | 3 | 2 | 3 | 4 | 2 | 4 | 3.05 |

Indian consumer apps earn just $0.06–0.09 per install in 14 days, against a $0.44 Health & Fitness global median ([RevenueCat 2025](https://www.revenuecat.com/state-of-subscription-apps-2025/)); the scaled winners (Omada, Hinge, Virta) are payer-funded. Independent evaluators found behaviour-only hypertension apps moved systolic BP by only \~1 mmHg ([PHTI](https://phti.org/wp-content/uploads/sites/3/2024/10/PHTI-Digital-Hypertension-Mgmt-Assessment-Report.pdf)), so the pitch to buyers is not “holistic” — it is **one vendor, measured HbA1c, BP and LDL change, and a partner clinician in the loop for medicines.**

### Consumer pricing

| Tier | India (₹ and USD) | Global (USD) | Includes |
| --- | --- | --- | --- |
| Free | ₹0 | $0 | Safety rules, 3 full checks a day, 1 lab report a month, English + Hindi read-aloud, urgent-help guidance |
| Plus | ₹1,999/yr ($21.3) or ₹249/mo ($2.65) | $59.99/yr or $9.99/mo | Unlimited checks, labels, menus, recipes, nudges, medicine schedule, trends |
| Family | ₹2,999/yr ($31.9) | $89.99/yr | Up to 4 profiles, caregiver alerts, weekly digest, remote consent controls |
| Care | ₹9,999/yr ($106) or ₹1,199/mo ($12.8) | $29.99/mo | Plus + monthly multi-condition dietitian review and an approved target plan |

Plus is priced against the calorie trackers people already pay for: MyFitnessPal Premium and Lose It! cost $79.99 a year and Cronometer Gold $59.99 ([NutriScan price index, Oct 2026](https://nutriscan.app/research/calorie-app-prices)). Rules: annual plans first (they retain 44.1% at one year vs 17.0% for monthly), UPI Autopay on the web in India, no upgrade prompts on any clinical screen, safety checks never paywalled.

### Partner (B2B2C) pricing and sequence

| Buyer | What they buy | Price (USD) | Sequence |
| --- | --- | --- | --- |
| Cardiometabolic pharma patient-support programmes (GLP-1, SGLT2i, statin, ARB brands) | White-label nutrition, adherence and lifestyle support bundled with the drug | $6.40–$10.60 per patient per year | **First paid channel, 2028** |
| Lab chains | “Explain my report + 90-day plan” for repeat cardiometabolic panels | Per report or revenue share | **First volume channel, 2027–28** |
| Dialysis chains (e.g., NephroPlus, 500+ clinics) | Renal module for patients and caregivers | \~$1.06 per patient per month | Design partner 2027; paid 2028 |
| Insurers (chronic-care riders) | Screening verification, engagement, outcome reports | $0.27–$0.53 per member per month | Pilot 2028; contract 2029 |
| Employers via wellness platforms | Chronic module in a benefits bundle | Per employee per year | 2029 |
| Hospitals | Post-discharge pathways, heart-failure monitoring with their staff | Per patient | 2029 |
| GCC insurers and telehealth providers | Arabic/English module for high-diabetes populations | Per member, priced in dollars | 2029–30 |
| US ACCESS participants, dietitian and nephrology practices | Software layer for cardio-kidney-metabolic tracks | 30–40% share of $360–$420 per patient (≈ $108–$168) | 2029 |
| API / licensing | Multi-condition engine + Indian dish layer for other platforms | Per call or per active user | 2029+ |

**Ethical guardrails (published).** Health data is never sold. Recommendations are never sponsored. Pharma programmes are firewalled from verdict logic.

## Unit economics

Care subscriptions and partner contracts carry the margin; India Plus is a funnel, not the business. Model inference is not the binding cost — people, dietitian time and acquisition are.

**Inference cost.** A heavy multi-condition user makes \~6 checks a day at \~4,500 input and 500 output tokens (≈ 810K input and 90K output tokens a month). Routing 85% of calls to a small model (Claude Haiku 5.5 or Gemini 2.5 Flash-Lite class) and 15% — conflicts and low-confidence cases — to a mid-tier model costs **$0.49 a month uncached and $0.29 with prompt caching**; lab and prescription parsing adds \~$0.15. The plan budgets **$0.37 per paying user per month** ($4.47 a year). Free users cost \~$0.05 a month and are treated as acquisition cost, which is why the free tier is capped.

| Per user per year (USD) | India Plus | India Care | Partner member (India) | Global Plus |
| --- | --- | --- | --- | --- |
| Price | $21.27 | $106.37 | $9.57 (blended) | $59.99 |
| Store / payment fees | $3.19 (15%) | $10.64 (10%, mostly UPI) | — | $9.00 (15%) |
| Model inference | $4.47 | $7.45 | $1.60 | $4.80 |
| Cloud | $1.02 | $1.06 | $1.02 | $1.20 |
| Dietitian and clinical ops | — | $31.91 (\~150 members per dietitian) | $1.91 | — |
| **Gross margin** | **$12.59 (59%)** | **$55.31 (52%)** | **$5.04 (53%)** | **$44.99 (75%)** |
| Annual renewal (assumed) | 50% | 65% | Contract-level | 50% |
| 3-year LTV (gross profit) | $22.02 | $114.63 | Contract value | $78.73 |
| CAC | $13.30 paid; $8.24–$10.64 blended | \~$15.96 via clinic or lab referral | Sales cost per contract | Must stay under \~$26 for 3× |
| **LTV : CAC** | **1.7× paid; 2.1–2.7× blended** | **7.2×** | High (few large contracts) | 3× with diaspora/organic channels |

Paid CAC comes from a \~$0.43 cost per install, 8% install-to-trial and 40% trial-to-paid. Blended gross margin rises from 40% (2027) to 68% (2031) as partner and global revenue grow and dietitian review becomes AI-assisted triage — the path US peers took (Hinge's gross margin reached 87% in Q3 2026).

## Go-to-market: India first, built for global

VeenaAI wins India through clinicians, labs and families, then follows the Indian diaspora into the GCC, UK and US, where dollar pricing and payer programmes lift revenue per user.

| Phase | Where | Who we reach | How | Target |
| --- | --- | --- | --- | --- |
| 0. Discovery (Nov 2026–Feb 2027) | Ahmedabad, Mumbai | 36 interviewees; 25–30 households in a concierge pilot | Founder + 2 dietitians check meals on WhatsApp against real labs and medicines | Go/pivot/kill gate, Mar 2027 |
| 1. Beachhead (Aug 2027–2028) | Ahmedabad → Gujarat → Mumbai, Pune | Multimorbid elders, their caregivers, busy professionals | Dialysis design partner; 2 diabetology clinics; 1 lab chain; Gujarati/Hindi content; WhatsApp community | 200–300 beta families in January 2027; public launch Feb 2027; 3,000+ payers by Sep 2027 |
| 2. National (2028–29) | Bengaluru, Hyderabad, Delhi NCR; Tamil, Telugu, Bengali, Marathi | Partner-funded members | Pharma patient-support programmes, lab chains, insurers, employer platforms | 100K partner members (2029) |
| 3. Diaspora + GCC (2028–2029) | UAE, then Saudi Arabia | NRI caregivers (9.96M Indians in the GCC), then local adults with diabetes (UAE 20.7%, Saudi 23.1% age-standardised) | Family plan in dollars; Arabic/English; a licensed UAE telehealth or insurer partner; data stored in-country | 7K global payers (2029) |
| 4. UK (2029) | England | South Asian diaspora (1.28M Indians), NHS-adjacent services | CE-marked device accepted long term; NHS DTAC assessment | Included in global payers |
| 5. US (2029) | Through an ACCESS participant | Medicare patients with diabetes/kidney disease; diaspora consumers | Revenue share of $360–$420 per patient; HIPAA, SOC 2 | 12K partner members (2031) |

### Channels, in priority order

1. **Clinician-led.** Nephrologists, diabetologists and dialysis centres recommend VeenaAI; patients arrive with confirmed reports. The founder's mother's dialysis centre is the design partner where the hardest rules are proven first.
2. **Lab chains.** Every cardiometabolic patient repeats HbA1c, lipid and kidney panels several times a year; “explain my report + 90-day plan” turns each report into an activation event.
3. **Pharma patient-support programmes.** Concentrated budgets and an urgent need for differentiation once drugs go generic.
4. **Family and diaspora.** Adult children (in India and abroad) are the highest-intent payers; Family plan, WhatsApp sharing and weekly digests are built for them.
5. **Content and community.** Story-led video in Gujarati, Hindi and English (“what Maa ate on dialysis day”), patient groups, and SEO answers to questions like “Can diabetics with kidney disease eat bananas?”

**CAC targets.** Blended consumer CAC $8–$11 in India; \~$16 via clinic or lab referral; under $26 in dollar markets. Partner contracts via founder-led sales until seed, then a partnerships lead.

## Product strategy: position on conflicts, prove on cardiometabolic outcomes

**Positioning statement.** *For adults living with one or more chronic conditions, and the families who care for them, who find that calorie apps track the wrong numbers and diet charts contradict each other, VeenaAI is the calorie and food tracker that reads your own prescriptions and lab reports, sets daily budgets for the nutrients your conditions require, and tells you — before you eat, in your language — whether a meal, packaged food or takeaway fits all your conditions and medicines together, and what to eat instead. Unlike MyFitnessPal, Healthify or a general AI assistant, VeenaAI tracks what your doctor cares about, resolves conflicts between your conditions within the targets your doctor sets, and shows which condition decided each answer.*

**Problem statement (for discovery).** We believe adults with chronic conditions, and their family caregivers, struggle to track and choose food because the trackers they can download count calories for weight loss, while the advice they get from doctors arrives one condition at a time, is rarely updated with new labs and often contradicts itself. This leads to both dangerous lapses and needless restriction. We believe they — or a payer acting for them — will pay for a tracker that knows their labs and medicines and gives one trusted answer across all their conditions.

**Opportunity–solution tree.**

| Opportunity (customer problem) | Solutions | First experiment |
| --- | --- | --- |
| Conflicting advice | One verdict with a per-condition breakdown; “decided by” line; clinician-set targets for contested numbers | Run 300 common Indian dishes against 12 reference profiles; clinician panel reviews conflicts |
| Stale advice | Lab-triggered target updates; trend memory; questions for the next visit | Concierge pilot: share of households sending a second report within 45 days |
| No time | 10-second checks; menu screenshots; one to three doable actions a day | Beta: share completing 3+ actions a week for 4 weeks |
| Care at a distance | Consent-based family view; missed-dose and threshold alerts; doctor-ready report | Fake-door Family plan pricing with a refundable pre-order |

**Hypotheses and pass criteria (tested in the January 2027 beta; the final $200K is released on them in March 2027).**

| # | Hypothesis | Test | Pass |
| --- | --- | --- | --- |
| H1 | Early adopters are mostly multimorbid | Waitlist asks conditions and medicines | ≥ 60% report 2+ conditions |
| H2 | Conflicting advice is a top-3 pain | Interviews, unprompted mentions | ≥ 50% raise it unprompted |
| H3 | Per-condition verdicts change food choices | 4-week concierge pilot, 25–30 households | ≥ 60% follow a verdict or swap weekly; ≥ 40% “very disappointed” to lose it |
| H4 | The engine adds value over single-condition advice | 300 dishes × 12 profiles vs best single-condition verdicts | ≥ 15% of verdicts differ; panel agrees with the engine in ≥ 90% of conflicts |
| H5 | Users keep feeding the profile | Concierge, then beta | ≥ 60% add a second report within 45 days |
| H6 | Families will pay | Fake-door pricing; ₹499 (\~$5.30) refundable pre-order | ≥ 8% of waitlist pre-pays; Family ≥ 30% of payers |
| H7 | Busy professionals act on micro-nudges | Beta cohort | ≥ 35% complete 3+ actions a week for 4 weeks |
| H8 | Older users can use the breakdown | Prototype test, 10 users aged 60+ | ≥ 80% finish photo + portion in < 45 s; ≥ 70% can say which condition decided |
| H9 | Partners have budget | 7 buyer conversations with a one-page offer | ≥ 1 paid letter of intent (pharma or lab chain) |
| H10 | Hindi voice lifts activation for 55+ | A/B test, read-aloud on vs off | ≥ 20% relative lift in Day-7 activation |

**Decision rules.** GO if H1, H3, H6 and H9 pass. PIVOT to a partner-first engine and API if users engage but won't pay. Narrower GO on the cardiometabolic core alone if H4 fails. KILL or reframe if H3 fails.

**What VeenaAI will not do:** diagnose, dose or change medicines; sell its own hardware; run a weight-loss-only programme; or launch any condition module before it passes its gates.

## Roadmap: Now, Next, Later

The roadmap ladders to five outcomes: **safety** (false-safe rate under 1%, zero hard-safety misses), **activation** (Day-7 activation 40%+), **retention** (Day-30 retention 40%+ in referred cohorts), **revenue proof** (two paid partner contracts) and **clinical proof** (a registered outcome study). Epics are ranked by RICE — Reach (users touched per quarter after launch) × Impact (0.25–3) × Confidence ÷ Effort (person-months); all inputs are estimates.

| Epic | Hypothesis (abridged) | Reach | Impact | Conf. | Effort | RICE | Horizon |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E1 Health profile: prescription + lab ingestion with confirm step | Auto-reading reports drives activation; confirmation keeps it accurate | 6,000 | 3 | 80% | 4 | 3,600 | **Now** |
| E5 English + Hindi read-aloud | Voice lifts 55+ activation | 4,000 | 2 | 80% | 2 | 3,200 | **Now** |
| E8 Green–amber–red escalation | Safe hand-offs are required for trust and regulation | 6,000 | 1 | 80% | 1.5 | 3,200 | **Now** |
| E4 Label and barcode scan (sodium, phosphate additives, KCl salt, sugar) | A sharp, low-error job that wins first-week trust | 4,000 | 2 | 80% | 2.5 | 2,560 | **Now** |
| E7 Medicine schedule + caregiver missed-dose alerts | One schedule across prescribers cuts missed doses | 4,000 | 2 | 60% | 2 | 2,400 | **Now** |
| E2 Multi-condition engine v1 + Tier-1 drug–food layer | The core moat | 6,000 | 3 | 70% | 6 | 2,100 | **Now** |
| E3 Food tracker: photo, search and barcode logging, daily condition budgets, Indian dish database, per-condition breakdown | The core loop and daily habit | 6,000 | 3 | 70% | 6 | 2,100 | **Now** |
| E6 Family mode with consent | The payer persona needs shared profiles | 3,000 | 2 | 70% | 2 | 2,100 | **Now** |
| E10 “Three small things today” | Doable actions build habit | 3,500 | 1 | 60% | 1 | 2,100 | **Now** |
| E14 Dietitian console (Care tier) | Unlocks the highest-LTV tier | 400 | 3 | 80% | 2 | 480 | **Now** (strategic override) |
| E9 Trend memory + adaptive targets | Lab-triggered updates raise retention | 4,000 | 2 | 60% | 3 | 1,600 | Next |
| E11 Recipe engine with arithmetic check | “Yes, but cook it like this” ends separate pots | 2,500 | 2 | 60% | 3 | 1,000 | Next |
| E12 Restaurant / takeaway menu check | Serves remote caregivers and travellers | 2,500 | 1 | 60% | 2.5 | 600 | Next |
| E16 Modules: heart failure, hypothyroidism, gout | Highest-overlap next conditions | 1,500 | 2 | 60% | 4 | 450 | Next |
| E17 Women's bundle: PCOS, anaemia (+ thyroid) | Opens a younger segment | 1,200 | 2 | 50% | 3 | 400 | Next |
| E13 Just-in-time nudges from calendar + wearables | Context lifts action but decays | 1,500 | 1 | 50% | 3 | 250 | Next |
| E18 ABDM health-record pull | Consent-based import reduces friction | 2,000 | 1 | 50% | 4 | 250 | Next |
| E20 Device sync: HealthKit, Health Connect, BP cuff, glucometer | Decision-grade data for alerts | 1,500 | 1 | 50% | 3 | 250 | Next |
| E15 Partner dashboard + outcome reporting | Required for paid partner contracts | 400 | 2 | 70% | 2.5 | 224 | **Next, Q3 2027** (strategic override) |
| E19 CGM sprints (retrospective insights) | Premium diabetes hook | 400 | 1 | 50% | 2.5 | 80 | Later |

**Dependencies.** E1 → E2 → E3 → E9 → E11; E7 needs E1's medicine map; E15 needs E14's audit trail; E18 needs DPDP and ABDM consent work. **Later:** COPD/asthma, gallbladder, cirrhosis (2029), cancer nutrition (2030), more Indian languages plus Arabic, B2B API, US compliance stack, home rehab adherence with hospitals, a clinician-facing decision-support product. **Not on the roadmap:** medicine dosing or titration, diagnosing new conditions, owned hardware, weight-loss-only programmes.

### Dated milestones

| When | Milestone |
| --- | --- |
| Dec 2026 | **Pre-seed first close ($300K)**; incorporate; CTO, two engineers and a partnerships and sales lead start; discovery interviews and a concierge pilot run alongside the build; grant applications |
| Jan 2027 | WhatsApp and web beta with 200–300 families via a dialysis centre and two diabetology clinics; diabetes and blood-pressure safety gates passed |
| Feb 2027 | **Public India launch** on Android and iOS, English and Hindi: diabetes and blood pressure, 50 recipes, the universal drug–food safety layer; Free and Plus; paid ads and creator campaigns start |
| Mar 2027 | **Final close ($200K)**, released on beta results |
| Apr–May 2027 | Kidney disease module incl. dialysis after its false-safe gate; 150 recipes; Family plan; DPDP readiness by 13 May 2027 |
| Jun–Jul 2027 | Care plan; Day-30 retention of 40%+; **first paid partner contract** (pharma or lab chain); seed raise opens |
| Sep 2027 | 3,000+ paying subscribers; cholesterol, obesity and fatty liver modules; 300 recipes across six cuisines |
| Q4 2027 | **$3M seed**; second partner contract; trial-registered outcome study enrolling |
| 2028 | Heart failure, thyroid, gout, PCOS and anaemia; Tamil, Telugu, Bengali, Marathi; diaspora and UAE launch; insurer pilot; ABDM integration |
| 2029 | COPD/asthma, gallbladder, cirrhosis; B2B API; study readout; UK and Saudi Arabia; US entry via an ACCESS participant; **Series A ($12–15M)** |
| 2030 | Base-case EBITDA breakeven; cancer nutrition with an oncology partner; EU decision under MDR and the AI Act |

## User stories for the MVP

Eight stories cover the “Now” epics, each with one testable scenario. Each maps to screens in the prototype.

**US-01 · Confirm what was read before it counts** (E1 · screens 05–06)

- **As a** caregiver uploading my mother's lab report, **I want to** see each extracted value beside the original crop and confirm or fix it, **so that** her profile is never built on a misread number.
- *Scenario:* low-confidence unit is caught. **Given** a lab report where the uric acid unit is unclear, **and given** the other 17 values were read clearly, **when** I open the review screen, **then** uric acid shows “Please check” with a Fix button and is excluded from the profile until I confirm it.

**US-02 · One verdict across every condition** (E2, E3 · screens 13–15)

- **As a** 68-year-old with diabetes, kidney disease and high blood pressure, **I want to** photograph my lunch and get one answer, **so that** I don't have to reconcile three diet charts myself.
- *Scenario:* the stricter rule wins and is named. **Given** my confirmed potassium is 5.2 mmol/L and my HbA1c is 7.4%, **and given** I confirmed 1 katori rajma and 1½ katori rice, **when** I tap “Check this plate”, **then** I see “Have less” with “Decided by diabetes and kidney health” and a suggested plate within 8 seconds.

**US-03 · Never a false “Go ahead” on a hard-safety case** (E2, E4 · screen 20)

- **As a** kidney patient on telmisartan, **I want** salt substitutes with potassium chloride flagged, **so that** a “healthy” product doesn't push my potassium up.
- *Scenario:* hard rule overrides everything. **Given** my profile includes kidney disease, potassium above 5.0 and an ARB, **when** I scan a salt whose label lists potassium chloride, **then** the verdict is “Skip today” with “Decided by: hard safety rule”, whatever the other conditions say.

**US-04 · Hear the answer in my language** (E5 · screen 14)

- **As an** elder who reads Hindi more easily than English, **I want to** hear the verdict and reason read aloud in Hindi, **so that** I understand it without help.
- *Scenario:* read-aloud. **Given** my language is set to Hindi, **when** I tap the speaker on a verdict, **then** the verdict word, deciding condition and swap are read aloud in Hindi.

**US-05 · One medicine schedule from two doctors** (E7 · screens 32–34)

- **As a** patient seeing a nephrologist and a diabetologist, **I want** both prescriptions merged into one schedule, **so that** I take the right tablet at the right time without a clash.
- *Scenario:* missed dose handled safely. **Given** my 8:30 PM medicines are due, **when** I tap “Not taking it”, **then** the app records it, tells me to check my prescription or pharmacist, says not to double the dose, and does not change any dose.

**US-06 · Share only what Mum agrees to** (E6 · screens 40–41)

- **As a** son living in another city, **I want to** see my mother's verdicts, medicine status and confirmed lab trends that she has shared, **so that** I can support her without surveillance.
- *Scenario:* consent is enforced. **Given** my mother has switched off “Mood check-ins” and “change conditions” is owner-only, **when** I open her profile, **then** I see neither her mood entries nor any edit control for conditions or medicines.

**US-07 · Contested targets are never guessed** (E2 · screen 31)

- **As a** caregiver for a father with kidney disease stage 4 and cirrhosis, **I want** the app to tell me when his doctors' protein targets conflict, **so that** nobody acts on an invented compromise.
- *Scenario:* unresolved conflict. **Given** kidney guidance gives 42–56 g and liver guidance gives 84–105 g of protein a day, **and given** no clinician-set target exists, **when** I check a high-protein food, **then** I see “Ask first” instead of a verdict, with an option to send the question to his doctor.

**US-08 · Urgent symptoms stop everything** (E8 · screen 45)

- **As a** user who reports chest pain, **I want** an immediate, plain instruction to get emergency care, **so that** a chat with an app never delays help.
- *Scenario:* red flag. **Given** I report chest pain in any flow, **when** the symptom is recorded, **then** a solid, non-animated urgent screen shows “Call 112” first, alerts my caregiver if I allowed urgent alerts, and shows no food or lifestyle content.

**Definition of done (every story).** Primary and edge flows work; loading, empty, error, offline and large-text states exist; VoiceOver labels and 48-pt targets; analytics events fire without sending health values to ad SDKs; clinical review signed off where a health decision is touched; automated tests pass, including the rules benchmark.

## The 45-screen iOS prototype

A clickable 45-screen iPhone prototype (390 × 844) shows the full product story, from a sample check before sign-up to the urgent-help screen. Open it here: [VeenaAI iOS prototype, 45 screens](https://claude.ai/artifact/F6bkyAevGttmceKn6pzSJ3). Press Play on any screen to click through.

**The tracker at the heart of it.** The daily loop lives in screens 09 (Today’s plate), 10 (the food diary with running totals per nutrient), 11–13 (log by photo, voice, barcode, label, menu, recipe or search, then confirm the portion), 14–16 (the verdict, every condition’s answer and the research behind it), 18 (the day’s balance after logging) and 37 (weekly patterns). Screens 19, 22 and 24–27 add what no calorie tracker in the category combines: Hindi voice logging, family recipes fixed by cooking method, a pre-checked week plan with groceries, safe fasting days and fluid limits.

**Design language: “Steel plate.”** Rebuilt to remove the generic AI look (dark glass, one neon accent, tracked capitals, identical cards). It is a light, native iOS app for readers in their 50s to 70s: a steel-grey ground, white grouped lists, one ballpoint-blue action colour (the colour of a doctor’s pen), 17-point body text and 44-point touch targets. Type comes from two Indian foundries with Devanagari built in: Anek for titles and numbers, Hind for text. The signature is Today’s plate, a steel thali seen from above whose katoris fill with the nutrients her conditions make matter. Verdicts always pair a fixed word, colour and shape (Go ahead circle, Have less diamond, Skip octagon, Ask first square), so they work for colour-blind users and read aloud. Flows follow patterns from MacroFactor, Lifesum, Apple Health, Monzo and Oura on pixlpin.com. No streaks, points or upgrade prompts on clinical screens.

| # | Screen | What an investor should notice |
| --- | --- | --- |
| 01 | Welcome | The plate on screen one; “One plate, checked against every condition”; English/हिन्दी |
| 02 | Sample check | Value before sign-up: a labelled sample person checks a banana |
| 03 | Who is this for? | Caregiver-first: “My mother or father” is a first-class choice |
| 04 | Conditions | Umbrella coverage, searchable, with honest status (full guidance vs safety checks) |
| 05 | Add documents | Prescription photo, lab PDF, ABHA or Apple Health import; stored in India |
| 06 | Check what we read | The lab table crop, an unclear unit flagged; nothing counts until confirmed |
| 07 | Food habits (new) | Diet, regional kitchens, fasting days and “someone else cooks” |
| 08 | Plan ready | Daily budgets with who set each one, MacroFactor-style “How did you set these?” |
| 09 | Today | The plate: four katoris for the nutrients her conditions make matter, calories in the centre |
| 10 | Food diary (new) | The day’s meals with running totals per nutrient and a pre-checked dinner |
| 11 | Check or log food | One sheet: photo, voice, barcode or label, menu, recipe, question, search 9,000 dishes |
| 12 | Meal camera | Dish detection with confidence on each item |
| 13 | Confirm portion | Katori steppers; “soaked overnight” lowers potassium |
| 14 | Verdict | “Have less: keep the rajma, halve the rice”, with the meal budget marked on each bar |
| 15 | Every condition | Six conditions and medicines, each with its own answer; the strictest decides |
| 16 | The research behind it | Rules with who set them; guidelines, trial and food data with evidence type |
| 17 | Safer swaps | Three swaps that keep the food and fix what decided the answer |
| 18 | Logged | The day’s balance after the meal and a 3-minute walk |
| 19 | Say what you ate (new) | Hindi voice logging, parsed into items and checked |
| 20 | Barcode: skip this | Potassium-chloride “lite” salt stopped for a patient on telmisartan |
| 21 | Restaurant menu | A menu screenshot ranked for tonight |
| 22 | Home recipe (new) | A family recipe checked per serving, fixed by a cooking method |
| 23 | Ask about a choice | “Wine at a wedding?” answered across diabetes, gout, BP and metformin |
| 24 | Week plan (new) | Seven dinners from dishes she already cooks, each pre-checked |
| 25 | Groceries (new) | A shopping list with what to leave on the shelf |
| 26 | Fasting days (new) | Ekadashi planned safely: waits for the doctor, fasting foods checked |
| 27 | Fluids (new) | A fluid limit for Papa’s stage 4 kidney disease, with dal and fruit counted |
| 28 | Health | Pinned results, medicines, readings, check-ins and connections |
| 29 | Readings (new) | Fasting sugar against target; glucometer and BP monitor synced |
| 30 | Potassium trend | Plain takeaway first, the lab range band, “On Friday’s question list” |
| 31 | Targets that disagree | Kidney vs liver protein ranges drawn apart; “Ask first”, never a guess |
| 32 | Medicines | One schedule merged from two prescribers |
| 33 | Medicine detail | Label-derived food rules feed every check; refill warning |
| 34 | Dose reminder | Private lock-screen text; safe missed-dose copy |
| 35 | How you feel (new) | A symptom check-in that routes red flags to urgent help |
| 36 | Reports and connections (new) | ABHA, Apple Health, devices, lab email forwarding |
| 37 | This week | Patterns, not causes; competence, not streaks |
| 38 | Ask Veena | Answers from her own records, and a safe “I can’t answer that” |
| 39 | Doctor report (new) | A one-page PDF for Friday’s visit with the questions ready |
| 40 | Family | The caregiver’s view of two parents |
| 41 | Sharing | Granular consent; only the patient edits conditions |
| 42 | Plans | What stays free, USD prices, “Not now” |
| 43 | Settings (new) | Text size, read aloud, language, quiet hours, data controls |
| 44 | Medical ID (new) | Conditions, medicines and emergency contact on the lock screen |
| 45 | Urgent help | Red-flag symptoms stop everything; call 112 or family |

All people, products and values in the prototype are illustrative. The production app is planned in React Native (Expo) so iOS and Android ship together — India is Android-heavy — with native modules for camera, HealthKit and Health Connect.

## Financial projections (USD)

In the base case, revenue grows from $1.4M in 2028 to $18.2M in 2031, EBITDA turns positive in 2030 (+$0.9M) and reaches +$3.0M (17% margin) in 2031, after a peak cumulative burn of $2.3M at the end of 2029. Every year comes about twelve months sooner than in the earlier plan because the app launches in February 2027, not October 2027. The pre-seed plus a $3M seed fund that burn.

&#91;embedded content: VeenaAI base-case model · 2027–2031 · USD at ₹94 = $1\]

Partner-funded members and dollar markets carry the growth: by 2031 they are more than half of revenue, which is why blended gross margin climbs from 40% to 68%.

### Drivers (average paying or enrolled users per year)

| Driver | 2027 | 2028 | 2029 | 2030 | 2031 |
| --- | --- | --- | --- | --- | --- |
| India Plus/Family payers @ $20.2 net | 3,000 | 25,000 | 80,000 | 170,000 | 240,000 |
| India Care payers @ $95.7 net | 300 | 2,500 | 8,000 | 17,000 | 24,000 |
| India partner-funded members | 8,000 | 50,000 | 200,000 | 500,000 | 750,000 |
| Partner price per member per year | $11.70 | $10.64 | $9.57 | $8.51 | $7.98 |
| Global consumer payers @ $55 | 0 | 2,000 | 12,000 | 35,000 | 55,000 |
| US partner members @ $120 VeenaAI share | 0 | 0 | 0 | 5,000 | 12,000 |
| API and licensing | — | — | $0.05M | $0.43M | $0.64M |
| Blended gross margin | 40% | 52% | 60% | 65% | 68% |
| Average headcount | 10 | 22 | 45 | 75 | 100 |

### Profit and loss (USD millions)

| Line | 2027 | 2028 | 2029 | 2030 | 2031 |
| --- | --- | --- | --- | --- | --- |
| India Plus/Family | 0.06 | 0.51 | 1.62 | 3.44 | 4.85 |
| India Care | 0.03 | 0.24 | 0.77 | 1.63 | 2.30 |
| India partner-funded | 0.09 | 0.53 | 1.91 | 4.26 | 5.98 |
| Global consumer | 0.00 | 0.11 | 0.66 | 1.93 | 3.02 |
| US partner-funded | 0.00 | 0.00 | 0.00 | 0.60 | 1.44 |
| API and licensing | 0.00 | 0.00 | 0.05 | 0.43 | 0.64 |
| **Total revenue** | **0.18** | **1.39** | **5.01** | **12.27** | **18.24** |
| Gross profit | 0.07 | 0.72 | 3.01 | 7.98 | 12.40 |
| People | 0.20 | 0.59 | 1.49 | 2.77 | 3.83 |
| Marketing and acquisition | 0.19 | 0.64 | 1.81 | 3.19 | 4.04 |
| Clinical, regulatory, compliance | 0.06 | 0.21 | 0.38 | 0.53 | 0.66 |
| Tech (fixed) and G&A | 0.05 | 0.15 | 0.34 | 0.59 | 0.85 |
| **EBITDA** | **−0.42** | **−0.86** | **−1.01** | **+0.90** | **+3.02** |
| Cumulative EBITDA | −0.42 | −1.28 | −2.30 | −1.40 | +1.62 |

### Scenarios

| Scenario | What changes from base | 2029 revenue | 2031 revenue | 2031 EBITDA | Peak cumulative burn |
| --- | --- | --- | --- | --- | --- |
| **Bear** | Volumes ×0.45; partner and US revenue one year late; gross margin −5 pts; API ×0.5; people ×0.8; marketing ×0.6 | $1.64M | $7.08M | −$2.54M (unmitigated) | $8.7M by 2031 unless costs are cut |
| **Base** | As above | $5.01M | $18.24M | +$3.02M (17%) | $2.30M (end-2029) |
| **Bull** | Volumes ×1.8; gross margin +3 pts; API ×1.5; people ×1.25; marketing ×1.4 | $9.00M | $32.63M | +$11.21M (34%) | $1.09M (2028); EBITDA-positive from 2029 |

The bear case is a trigger, not a destination: without two paid partner contracts by mid-2028, VeenaAI defers the US and the Series A, cuts paid marketing and runs India as a lean partner-funded business. **Peer benchmarks argue for humility:** Sugar.fit reached $7.1M revenue at about a −68% EBITDA margin after about $26M raised; Ekincare reached about $9.9M; Fitterfly stayed near $1.3M before its sale. VeenaAI's base case claims more revenue with less capital because it carries no device costs, uses AI-first coaching and relies on referral and partner acquisition — the central claim investors will test, and the one the seed milestones test early.

## Clinical evidence and safety plan

The most dangerous error is a false “Go ahead” for a fragile profile — potassium-chloride salt for a patient with high potassium on an ARB, or a sulfonylurea user fasting until moonrise. The evidence plan is built around that number first, then around the outcomes buyers pay for.

| Stage | When | What | Gate |
| --- | --- | --- | --- |
| 0. Technical validation | Q2–Q3 2027 | 1,000 Indian dishes with weighed portions × 12 reference profiles, scored by a dietitian panel; a 200-case hard-safety set; \~1,000 lab reports from major Indian chains | False-safe < 1% overall and < 0.5% for kidney 4–5, dialysis and heart failure; zero hard-safety misses; ≥ 98% confirmed extraction accuracy |
| 1. Beta safety and usability | H2 2027 | 400–600 users; every flagged verdict audited; monthly incident review with the advisory board | No serious safety incident |
| 2. Pragmatic controlled study | 2028–29 | \~300 multimorbid adults via a lab partner and clinics, trial-registered (CTRI), 6 months; dialysis sub-study of \~150 | Endpoints below |
| 3. RCT + health economics | 2029–30 | Randomised trial with cost analysis for insurers; evidence for CDSCO, FDA or SFDA submissions | Payer-grade evidence |

| Condition | Primary endpoint | Benchmark from the literature | VeenaAI target (estimate) |
| --- | --- | --- | --- |
| Diabetes / prediabetes | HbA1c at 6 months | Dietitian nutrition therapy lowers HbA1c 0.3–2.0% ([ADA 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12690188)) | −0.5% vs control |
| Hypertension | Home systolic BP (validated cuff) | Behaviour-only apps \~−1 mmHg ([PHTI](https://phti.org/wp-content/uploads/sites/3/2024/10/PHTI-Digital-Hypertension-Mgmt-Assessment-Report.pdf)); with medication management more | −5 mmHg with a partner clinician titrating medicines |
| Cholesterol | LDL-C | TEXT ME trial −5 mg/dL | −8 mg/dL |
| Obesity / fatty liver | Weight %, ALT, FIB-4 | ≥ 5% weight loss gives metabolic benefit | ≥ 5% loss in 30% of overweight users |
| Kidney / dialysis | Potassium episodes > 6.0; phosphorus; weight gain between sessions | Personalised education cut serum potassium in a 250-patient Karnataka RCT | 30% fewer K > 6.0 episodes |
| Medicine adherence | Proportion of days covered | SMS raised adherence from \~50% to 67.8% (short trials) | +10 points; zero double doses |
| Heart failure (2028+) | Days lost to admission or death | TIM-HF2 staffed telemedicine: mortality HR 0.70 | Set with the hospital partner |

**Architecture as a safety feature.** (1) A vision model proposes dish candidates; the user confirms dish and portion in household measures. (2) Nutrients come only from IFCT 2017, USDA FoodData Central and VeenaAI's validated cooked-dish table — the language model never produces a nutrient number. (3) A versioned, deterministic engine decides. (4) The language model explains, constrained to the engine's output. (5) Uncertainty is shown as ranges; low confidence triggers one clarifying question. (6) Red flags trigger escalation copy, never treatment advice. (7) Dietitians audit a sample of outputs and every recipe for high-fragility profiles. Every decision is reproducible from its stored profile version and rule version.

**Honest calibration.** India's Diabetes Prevention Programme cut incidence by 28.5% — about half the US effect — and the large Indian mWellcare trial found no BP or HbA1c difference from decision support plus SMS. Reminders alone will not be sold as clinical benefit; claims follow evidence.

**Governance.** A multi-specialty advisory board (diabetologist, nephrologist, cardiologist, hepatologist, clinical pharmacologist, senior clinical dietitian), a named clinical safety officer by seed, ICMR AI-ethics principles, and change control that re-runs the benchmark before every rule or model release.

## Regulation, privacy and market entry

In every target market, software is classified by its intended purpose and claims. Food and lifestyle education can stay outside device rules; patient-specific verdicts and drug–food alerts may fall inside them. VeenaAI therefore launches as education and tracking against clinician-set targets, presents medicine notes as label-derived information to confirm with a pharmacist, keeps high-acuity monitoring inside clinical partners, holds a regulated “VeenaAI Clinical” version in reserve, and **obtains a formal classification opinion before the India launch**.

| Market | Rules that apply (as of Nov 2026) | What it means for VeenaAI | Action |
| --- | --- | --- | --- |
| **India — privacy** | DPDP Rules notified 13 Nov 2025; consent managers from Nov 2026; most duties from 13 May 2027. Penalties up to ₹250 crore (about $26.6M) for weak safeguards and ₹200 crore (about $21.3M) for unreported breaches ([AZB](https://www.azbpartners.com/bank/update-indias-digital-personal-data-protection-framework-comes-into-effect/)) | Launch lands inside the window; family mode creates multi-person consent | Build to the May 2027 standard from day one; 18+ only; patient-controlled caregiver consent; India-region hosting; DPIA; 72-hour breach runbook |
| **India — device** | CDSCO medical-device software guidance (draft Oct 2025, reported final Jul 2026): wellness apps excluded; Class A–D by risk; AI must document training data and test for bias in Indian populations ([Cyril Amarchand](https://corporate.cyrilamarchandblogs.com/2026/01/medical-device-as-software-has-cdsco-guidance-changed-the-rules/)) | Patient-specific verdicts resemble Class A/B; heart-failure alerts could be B/C | Clinician-set targets; time-bound “Skip today” wording; versioned rules; quality system from day one; dossier ready for 2029 |
| **India — other** | ABDM (93 crore+ ABHA accounts); Telemedicine Guidelines (doctors only); ICMR AI ethics | Consent-based record import; dietitians, not doctors, in the Care tier | ABDM integration 2028; ethics committee and CTRI for studies |
| **UAE** | Federal Law 2/2019 keeps health data in the UAE by default, with consent-based exceptions; Abu Dhabi requires app-based health services to register ([CMS Law](https://cms.law/en/are/legal-updates/uae-health-data-new-data-transfer-permissions)) | In-country hosting; a licensed local partner | UAE region hosting; partner with a licensed telehealth provider or insurer |
| **Saudi Arabia** | PDPL; draft amendments (Oct–Nov 2026) would require in-Kingdom storage and 72-hour breach reporting; SFDA medical-software guidance follows IMDRF ([SFDA](https://sfda.gov.sa/en/guide/guidance-software-medical-device)) | Similar to India's device logic | Enter after UAE with an SFDA assessment |
| **UK** | CE-marked devices accepted in Great Britain long term (confirmed Oct 2026); UKCA remains; refreshed NHS DTAC since Apr 2026 | Easiest Western entry | Class I self-declaration where applicable; DTAC for NHS-adjacent partners |
| **US** | FDA wellness and clinical-decision-support guidance (Jan 2026): relief for clinician-facing tools, not patient-facing ones ([Faegre Drinker](https://faegredrinker.com/en/insights/publications/2026/1/key-updates-in-fdas-2026-general-wellness-and-clinical-decision-support-software-guidance)); FTC Health Breach Notification Rule; HIPAA when working with ACCESS participants | Patient-facing verdicts need careful claims; partner channel brings HIPAA | No ad SDKs; BAAs with cloud and model vendors; clinician-facing version for partners; retrospective CGM insights only |
| **EU** | MDR Rule 11 places decision-informing software at Class IIa+; AI Act Omnibus moved high-risk duties for medical-device AI to 2 Aug 2028 | Core proposition is regulated | Later phase, with a certified version |

**Safer wording vs risky wording.**

| Use | Avoid |
| --- | --- |
| “One answer that considers all the conditions and medicines you've added” | “Manages all your diseases”; “your AI doctor” |
| “Food and timing notes from your medicine's label; confirm with your pharmacist” | “Checks your drug interactions”; “safe with your medicines” |
| “This value is above your lab's range; discuss it with your doctor” | “You may have diabetes / kidney disease” |
| “Have less” / “Skip today”, tied to this portion and today's report | “Dangerous”, “never eat”, “toxic for you” |
| “Helps you follow your care plan” | “Reverses diabetes”, “prevents dialysis” |

On research claims specifically: say “built on published clinical guidelines and peer-reviewed research, reviewed by specialists”; avoid “backed by every medical study”, “science-proven” or “clinically proven” until VeenaAI's own trial has reported.

## Risks and how each is contained

The binding risks are weak Indian willingness to pay, a rising evidence bar, regulatory grey zones and scope creep. Each has a named mitigation and, where relevant, a trigger that changes the plan.

| Risk | Likelihood / impact | Mitigation |
| --- | --- | --- |
| Clinical harm from a false “Go ahead” | Medium / severe | Fixed resolution order; hard-safety rules first; no model-generated numbers; ranges and clarifying questions; each condition module ships only after its false-safe gate; dietitian audits |
| Launching before the market is validated | Medium / high | Discovery and a concierge pilot run alongside the build; a January beta before the public app; the final $200K is released on beta results; pivot criteria written before launch |
| Scope creep: covering every disease at once | High / high | Module gates (15% of users, benchmark, specialist sign-off); cardiometabolic-only clinical claims until 2028; honest “safety rules only” labels |
| Weak or contested evidence in long-tail conditions | High / medium | Clinician-set parameters for contested targets; evidence grades shown; no numeric claims where guidelines disagree |
| Drug–food alert liability and device reclassification | Medium / high | Label-derived wording; pharmacist sign-off; versioned rules; regulatory dossier; classification opinion before launch; professional indemnity cover |
| Buyers reject behaviour-only tools | High / high | Partner-clinician medicine titration; controlled study on HbA1c, BP and LDL; outcome-linked pricing later |
| Big Tech and Healthify commoditise lab reading and meal logging | High / medium | Compete on conflict resolution, Indian food and prescriptions, published safety metrics, evidence and partnerships |
| Weak Indian consumer willingness to pay ($0.06–0.09 per install in 14 days) | High / high | Partner-funded revenue first; annual and family plans; Plus run as a funnel; dollar pricing via diaspora and GCC |
| Photo portion errors (30–45%) on Indian dishes | High / medium | Household-measure correction; label and search paths; ranges; proprietary weighed-photo dataset |
| Long, concentrated B2B sales cycles | Medium / medium | Several buyer types in parallel; per-member pricing; outcome reports |
| Data breach (DPDP fines up to \~$26.6M; FTC; GCC localisation) | Low–medium / severe | Regional hosting; no ad SDKs; encryption; DPIA; breach runbook; ISO 27001 or SOC 2 by seed |
| Low digital literacy among elders | High / medium | Caregiver-first design; voice; WhatsApp; clinic-assisted onboarding; urban focus first |
| Solo-founder bandwidth (studies, caregiving, fundraising) | High / high | Technical co-founder before the first close; advisory board; documented processes |
| Model-vendor dependency and cross-border data | Medium / medium | Provider abstraction; regional endpoints; data-processing and business-associate agreements; small-model fallbacks |
| Mascot causes over-trust | Medium / medium | Stylised character; evidence voice; serious mode on Skip and urgent screens; persistent hand-off to clinicians |
| Rupee weakness (fell \~6% in 2026) | Medium / low | Costs mostly in rupees; dollar revenue from 2028; at ₹100 = $1 the 2031 EBITDA is unchanged (\~$3.0M) |

**Plan-changing triggers.** If beta Day-7 activation is below 30% in January 2027: hold the public launch, fix onboarding first, and take the final $200K only on the fixed numbers. If two paid partner contracts have not materialised by mid-2028: defer US entry and the Series A, cut paid marketing, freeze new modules after the cardiometabolic core, and run India as a lean partner-funded business. If beta paid conversion falls below 1.5%: go partner-first and de-emphasise consumer monetisation in India. If model cost per active user exceeds $1.20 a month at 10K monthly users: push on-device inference and route 90%+ of calls to small models.

## Team and hiring

A seven-person core ships the first release in ten weeks, December 2026 to February 2027, for about **$52K**; the first two moves are a technical co-founder and a multi-specialty clinical board, because a solo non-technical founder in an AI-and-clinical product is the risk investors discount most.

**Founder.** Solo founder and CEO (PGDM, MICA Ahmedabad), product and go-to-market lead, and caregiver to a mother with kidney disease approaching dialysis alongside diabetes and high blood pressure. Has already produced the design system, PRD, financial model and 45-screen prototype. A full-time start date will be fixed before the first close.

| Phase | Hires (average headcount) | Why |
| --- | --- | --- |
| Pre-seed (Dec 2026–Nov 2027, \~10) | Technical co-founder / CTO (backend + applied AI, about $25.5K cash + meaningful equity); 2 React Native engineers ($10.6–16K each); backend/ML engineer (about $21K); 2 clinical dietitians, renal and cardiometabolic (about $4.8K each); part-time clinical pharmacist; part-time medical research analyst for the evidence library; part-time designer; partnerships and sales lead for pharma, lab and dialysis contracts (about $28K); fractional privacy and regulatory counsel | Ship the February 2027 app, engine v1 and the module benchmarks; run the concierge pilot alongside the build |
| Seed (2028–29, 22 → 45) | ML engineer (vision/OCR); QA and clinical-safety engineer; 3–5 Care-tier dietitians; partnerships lead (pharma, labs); vernacular growth marketer; clinical research coordinator; data protection officer; clinical safety officer | Scale Care and partners; run the outcome study; add modules; meet DPDP duties |
| Series A (2029+, 70 → 100) | US general manager and compliance lead; insurer and network sales; GCC country lead; data scientist; regulatory affairs | US entry via partners; regulated version; insurer contracts |

**Clinical advisory board (on honoraria or equity).** Diabetologist or endocrinologist, nephrologist, cardiologist, hepatologist, clinical pharmacologist and a senior clinical dietitian; a pulmonologist and an oncology dietitian join as their modules approach.

| First release cost (10 weeks, Dec 2026–Feb 2027) | USD |
| --- | --- |
| Salaries (team above) | $40,000 |
| External dietitian panel: 300 dishes and 50 recipes across 6 profiles | $3,200 |
| Privacy, legal, DPIA and DPDP groundwork | $4,000 |
| Clinical advisory honoraria | $1,600 |
| Cloud, WhatsApp API and model inference (build + beta) | $1,200 |
| Test devices (Android range, BP cuffs, glucometers) | $2,100 |
| **Total** | **\~$52,000** |

Security certification (SOC 2 or ISO 27001, \~$10–25K in year one) is timed to the first insurer or US partner. The first pragmatic outcome study is budgeted at \~$48–64K inside the seed round (an estimate).

**Recommended stack.** React Native (Expo) for iOS and Android; Python/FastAPI and Postgres (with pgvector and TimescaleDB) in a regional cloud; a versioned rules service independent of any model; a model router (small vision model for routine checks, mid-tier for conflicts) behind a provider abstraction; no free API tiers; StoreKit 2/RevenueCat, Razorpay and Stripe for billing.

## The ask: $500,000 pre-seed

VeenaAI is raising **$500,000 on a SAFE/iSAFE or CCPS**, with a **$300,000 first close in December 2026** so the build starts at once, and the **$200,000 balance in March 2027**, released on the January beta results. It funds 12 months at about $38,800 a month, including $12,500 a month for marketing, advertising and sales, so the February 2027 launch is backed by paid acquisition and a partnerships and sales lead from day one. The money reaches the seed milestones by November 2027 and is designed to earn a **$3M seed in Q4 2027**. Pre-seed plus seed ($3.5M) covers the base case's $2.3M peak burn with headroom.

| Use of funds | Share | USD |
| --- | --- | --- |
| Product and engineering (the February app, engine, dish database, recipe kitchen, safety pipeline) | 35% | $175,000 |
| Marketing, advertising and sales (paid ads on Meta, Google and YouTube about $66K; partnerships and sales lead about $28K; dietitian creators and vernacular video about $25K; launch PR and clinic camps about $15K; CRM, sales material and conferences about $16K) | 30% | $150,000 |
| Clinical and safety (dietitians, pharmacist, specialty advisers, evidence library, benchmark, recipe sign-off, beta audits) | 14% | $70,000 |
| Partner pilots (dialysis centre and clinic beta, lab onboarding) | 8% | $40,000 |
| Privacy, legal, compliance (DPDP, security, dossier groundwork) | 6% | $30,000 |
| Buffer | 7% | $35,000 |
| **Total** | **100%** | **$500,000** |

**Non-dilutive alongside it.** Up to \~$53–74K from India's Startup India Seed Fund (grants up to \~$21K), Startup Gujarat support and a BIRAC BIG-style grant, sequenced so one scheme does not disqualify another. Grant income is not counted in the financial model.

**Context for the size.** Indian pre-seed cheques usually run $27K–$213K (₹25 lakh–₹2 crore); recent healthtech pre-seeds include Fastest.Health (about $128K) and Preventify (about $213K). The average Indian seed cheque rose to about $1.3M in H1 2026 as round counts fell 47% ([StartupFeed/Tracxn](https://startupfeed.in/seed-funding-2026-india-bigger-cheques/)); the median early-stage ticket was $1.2M in Q3 2026 ([Inc42](https://inc42.com/buzz/startup-funding-crawls-up-5-yoy-to-2-2-bn-in-q3-2026-as-investors-get-picky/)). The ask sits above a typical Indian pre-seed because a whole-person engine needs multi-specialty clinical validation and a February launch needs paid acquisition and a sales lead from day one, and it is credible only with a technical co-founder committed when the round opens and the concierge pilot running alongside the build. Targeting 10–15% dilution (a convention, not a sourced benchmark) implies a $3.3–5M post-money.

**Milestones this money buys (seed readiness, Q4 2027).**

- [ ] Jan 2027: WhatsApp and web beta with 200–300 families; diabetes and blood-pressure safety gates passed
- [ ] Feb 2027: app live in India in English and Hindi, with diabetes, blood pressure, 50 recipes and the universal safety layer
- [ ] Apr 2027: kidney module live after its gate: false-safe rate under 1% (under 0.5% for high-fragility profiles) and zero hard-safety misses
- [ ] Jun 2027: Day-30 retention of 40%+; 60%+ of active users with two or more conditions, and a measured conflict rate in VeenaAI's own data
- [ ] Jul 2027: first paid partner contract (pharma programme or lab chain)
- [ ] Sep 2027: 3,000+ paying subscribers and $80–110K annualised revenue
- [ ] Nov 2027: second paid partner contract with a different buyer type, two insurer or network letters of intent, and a trial-registered outcome study enrolling

**What comes next.** The **$3M seed (Q4 2027)** funds the outcome study, partner scale-up, the heart-failure/thyroid/gout modules and the women's bundle, four more Indian languages, the diaspora and UAE launch, and \~20 months to Series A readiness — the Indian median seed-to-A interval, at a time when seed-to-A conversion has fallen from \~13% to \~5%. The **Series A ($12–15M, 2029)** funds US entry and the regulated version; Indian chronic-care peers raised $11–12M Series A rounds.

## Pitch narrative: 12 slides

The deck tells one story: food trackers are a proven habit built for the wrong patient; a real family's contradicting diet charts show the gap; an engine under the log closes it; proof is built where buyers already pay; and a capital-light path leads to a global platform.

| # | Slide | Core message | Proof point on the slide |
| --- | --- | --- | --- |
| 1 | Title and hook | “My mother has kidney disease, diabetes and high blood pressure. Her three diet charts disagree.” VeenaAI: one caring answer across all your conditions | The founder's own story; the three verdict shapes |
| 2 | Problem | Calorie apps track the wrong numbers for the sick; chronic illness comes in clusters and advice comes one disease at a time | 72–91% of Indian condition-holders 60+ have another; 51% of US adults have 2+; potassium and protein conflicts |
| 3 | Why now | Demand proven, conflicts unsolved; payers paying; rules crystallising | ChatGPT Health, Google Health Coach; CMS ACCESS $360–$420 per patient; DPDP May 2027; $0.29–0.49 inference per heavy user a month |
| 4 | Product demo | Prescription + lab upload → profile → scan rajma chawal → verdict with breakdown → caregiver view → the recipe kitchen rewrites rajma for her conditions | Live click-through of the 45-screen prototype (screens 05, 06, 09, 14, 15, 20, 40) |
| 5 | The engine | Rules decide in a fixed safety order; the model only explains | Five-step order; evidence library from guidelines and PubMed-indexed research; protein conflict (42 vs 56 vs 84–105 g); false-safe gates |
| 6 | Umbrella, sequenced | Whole-person from day one; full modules earned through gates | 15-condition roadmap 2027–2030; 15% / benchmark / specialist gates |
| 7 | Market | India TAM $10.4B → SAM $1.55B → launch segment $0.77B; global expansion SAM $10.9B; global TAM $36B | Bottom-up, de-duplicated sizing |
| 8 | Business model and go-to-market | Free funnel, partner-funded revenue; India → diaspora → GCC → UK → US | Pricing in USD; pharma, labs, dialysis first; ACCESS in the US |
| 9 | Competition and moat | Trackers own the habit, programmes own the payers; nobody tracks condition budgets from your own labs or gives one verdict across conditions on Indian food; recipe libraries filter by tags, VeenaAI rewrites the recipe for the person | 2×2: reads your labs and medicines vs resolves conflicts; moat stack |
| 10 | Evidence and traction | What has been validated, what the next 12 months prove | Discovery and concierge results (to add after Feb 2027); benchmark gates; trial-registered study design |
| 11 | Financials | Capital-light path to profit | $18.2M revenue and +$3.0M EBITDA in 2031, breakeven in 2030; peak burn $2.3M; Care LTV:CAC 7.2×; bear and bull cases |
| 12 | Team, vision and ask | Founder-market fit; co-founder and clinical board; the intelligence layer between people, their records and their daily choices | $500K pre-seed → launch, growth and seed milestones |

**One-minute pitch (read aloud).** “Hundreds of millions of people track their food, and the apps they use were built to lose weight. But if you have diabetes and kidney disease, calories are the wrong number. You need to know carbs, potassium, sodium and phosphorus, against limits set by your own lab reports — and most people with one chronic illness have another, so the limits conflict. My mother has kidney disease, diabetes and high blood pressure; the banana her diabetes chart allows, her kidney chart forbids, and no tracker could tell her whether her lunch was safe. VeenaAI is the calorie and food tracker for people with chronic illness. Upload your prescriptions and lab reports once; log a meal by photo, barcode or menu; and before you eat, get one answer — Go ahead, Have less or Skip today — with the condition that decided it and what to eat instead, in your language. Every rule comes from clinical guidelines and peer-reviewed research, signed off by specialists; rules decide, AI only explains, and your doctor's targets win. We launch in India in February 2027 through dialysis centres, lab chains and pharma programmes, follow the diaspora to the Gulf, the UK and the US, and turn profitable in 2030 and reach $18 million in revenue by 2031, on about $2.3 million of peak burn. We're raising $500,000 to launch in February, prove the tracker is safe and that families and partners will pay.”

## Appendix

### Key assumptions

- **Currency.** All figures in USD at ₹94 = $1 (the rupee closed at 94.20 on 13 Nov 2026 and traded at 93.6–93.7 on 17–18 Nov). The rupee fell about 6% in 2026; at ₹100 = $1, 2031 revenue is $17.4M and EBITDA $3.0M. The model was moved about a year earlier in late November 2026, when the launch moved from October 2027 to February 2027.
- **Volumes are averages** of paying or enrolled users in each year; consumer prices are net of discounts (India Plus/Family ₹1,900 ≈ $20.2, Care ₹9,000 ≈ $95.7); partner price falls from $11.70 to $7.98 per member per year as insurer and employer contracts grow in the mix.
- **Not in the numbers:** grants, the prevention funnel, anaemia/PCOS/gout-only populations, UK and diaspora consumer sizing, data licensing.
- **Prevalence figures** are mostly self-reported and understate reality; Indian figures for gout, gallstones, heart failure and cirrhosis are not reliable and are marked as such. Personas are hypotheses until discovery interviews are done.

**Positioning update (24 Nov 2026).** The concept is now presented as a calorie and food tracker for people with chronic illnesses. The engine, condition roadmap, pricing, market sizing and financial model are unchanged; what changed is the product's front door (a familiar food tracker) and the competitive frame (calorie trackers as well as chronic-care programmes).

### How the 14 source files were reconciled into one concept

| Source file | What it contributed | Where it differed, and what this document uses |
| --- | --- | --- |
| Holistic chronic-care plan (Nov 2026) | The backbone: whole-person thesis, engine, condition sequence, market sizing, financial model, roadmap, regulation | Rupee figures converted to USD at today's rate; competitors and regulation refreshed to Nov 2026 |
| Comprehensive PRD v1 (iOS) | Requirements, verdict system (circle / diamond / octagon), data model, APIs, acceptance criteria, safety gates | Used as the product spec; production stack set to React Native for iOS + Android together |
| Design system and journey prompts | “Luminous Clinical Glass” visual language, journeys, gamification ethics | Its Safe/Caution/Avoid labels replaced by the PRD's Go ahead/Have less/Skip today |
| Gamification screens (HTML) | Rings, weekly insight, mastery signals | Streaks and “goals met %” rings dropped; kept competence evidence and a pausable weekly rhythm |
| Startup concept document v1.0 | Product pillars, provenance-first data, 90-day validation plan, metrics | Its “pick one narrow wedge” advice resolved as “whole-person product, cardiometabolic proof” |
| 15-slide pitch deck + business plan (Nov 2026) | Grant-first funding, Ahmedabad/Gujarat launch, NRI caregiver channel, GCC as second market, failed Indian players | Adopted the GCC and diaspora path; pre-seed size now $500K, with $150K for marketing, advertising and sales |
| Nirvana Health founder package (May 2026) | Food-is-medicine evidence, global competitors, US entry via dialysis chains and Medicare plans | Working name retired in favour of VeenaAI; US entry now via ACCESS participants |
| Startup Plan 1 (brutally honest review) | AI cost trap, liability, CAC realities, “stop if under 10 paying users at month 6” | AI cost solved with routing and caching ($0.29–0.49 per heavy user a month); stop-rules kept as triggers |
| Business plan and market analysis | Freemium tiers, 4Ps, Ansoff, business model canvas, “not a GPT wrapper” | Its 10M-user, $29M-by-year-5 projection replaced by the bottom-up base case |
| V1, V2, V3 market reports | CKD-first nutrition gap; wearable micro-nudges for busy professionals; consumer wellness (gut, hormones, sleep) | Kidney became one module and one channel; micro-nudges became “three small things”; wellness kept as a later prevention funnel |
| Technical plan + NutriGuard build prompt | Stack, infrastructure costs, security, phased build | Simplified to a modular monolith with a separate rules service |

### Sources (opened for this document or cited in the source plan)

- Market: [IDF Diabetes Atlas 11th ed.](https://idf.org/news-and-resources/news/idf-diabetes-atlas-11th-edition/) · [IDF MENA factsheet](https://international-diabetes-federation.s3.eu-west-1.amazonaws.com/media/uploads/sites/3/2025/08/IDF_Atlas_11_2025_MENA_Factsheet.pdf) · [WHO hypertension, Sep 2025](https://www.who.int/news/item/23-09-2025-uncontrolled-high-blood-pressure-puts-over-a-billion-people-at-risk) · [GBD CKD via AJMC](https://www.ajmc.com/view/global-ckd-burden-nearly-doubles-since-1990-reaching-788-million-adults-worldwide) · [MASLD via AJMC](https://www.ajmc.com/view/fatty-liver-disease-could-affect-1-8-billion-people-by-2050) · [CDC multimorbidity 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12007472/) · [LASI multimorbidity](https://pmc.ncbi.nlm.nih.gov/articles/PMC9885687/) · [MEA overseas Indians](https://mea.gov.in/population-of-overseas-indians.htm) · [Grand View digital health](https://grandviewresearch.com/industry-analysis/digital-health-market) · [Rupee rate, HDFC Sky](https://hdfcsky.com/news/rupee-falls-8-paise-to-close-at-94-20-against-us-dollar)
- Competitors and funding: [ChatGPT Health](https://openai.com/index/introducing-chatgpt-health/) · [Google Health Coach](https://techcrunch.com/2026/05/07/googles-9-99-per-month-ai-health-coach-launches-may-19/) · [Omada Q3 2026](https://finviz.com/news/418058/omada-health-beats-consensus-but-misses-the-whisper-as-third-guidance-raise-collides-with-slowing-growth-and-a-cloudier-2027) · [Function Health](https://techcrunch.com/2025/11/19/function-health-closes-298m-series-b-at-a-2-5b-valuation-launches-medical-intelligence) · [Healthify–Berry Street](https://inc42.com/buzz/khosla-ventures-backed-healthify-merges-with-us-based-berry-street/) · [PB Health–Fitterfly](https://inc42.com/buzz/pb-health-acquires-fitterfly-to-strengthen-chronic-care-offerings) · [Sugar.fit FY25](https://entrackr.com/fintrackr/sugarfit-posts-77-revenue-growth-in-fy25-narrows-losses-11002610) · [Ultrahuman](https://inc42.com/buzz/ultrahuman-bags-70-mn-to-build-an-integrated-healthtech-platform/) · [Nourish](https://athletechnews.com/nourish-raises-100-million-series-c-funding-round/) · [Swasth.AI](https://pharmeasy.in/blog/introducing-swasth-ai-your-personal-ai-assistant-for-smarter-health-insights-on-lab-reports/) · [Bioscript](https://play.google.com/store/apps/details?id=com.bioscript.ai) · [EatSafe](https://apps.apple.com/mx/app/eatsafe-ai/id6754229820) · [India seed cheques](https://startupfeed.in/seed-funding-2026-india-bigger-cheques/) · [Q3 2026 India funding](https://inc42.com/buzz/startup-funding-crawls-up-5-yoy-to-2-2-bn-in-q3-2026-as-investors-get-picky/)
- Evidence and payers: [PHTI hypertension report](https://phti.org/wp-content/uploads/sites/3/2024/10/PHTI-Digital-Hypertension-Mgmt-Assessment-Report.pdf) · [PHTI diabetes evaluation 2026](https://hitconsultant.net/2026/08/31/peterson-health-technology-institute-phti-new-evaluation-digital-diabetes-glp1-cgm/) · [CMS ACCESS](https://cms.gov/priorities/innovation/innovation-models/access) · [ACCESS payment rates](https://www.afslaw.com/perspectives/health-care-counsel-blog/cms-access-model-update-payment-rates-and-performance-targets) · [ADA Standards of Care 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12690188) · [ICMR-NIN Dietary Guidelines 2024](https://www.nin.res.in/dietaryguidelines/pdfjs/locale/DGI24thJune2024fin.pdf) · [RevenueCat 2025](https://www.revenuecat.com/state-of-subscription-apps-2025/)
- Regulation: [DPDP Rules (AZB)](https://www.azbpartners.com/bank/update-indias-digital-personal-data-protection-framework-comes-into-effect/) · [CDSCO software guidance](https://corporate.cyrilamarchandblogs.com/2026/01/medical-device-as-software-has-cdsco-guidance-changed-the-rules/) · [ABHA records](https://newsonair.gov.in/over-104-crore-health-records-linked-to-over-93-crore-abha-accounts-says-govt/) · [UAE health-data transfers](https://cms.law/en/are/legal-updates/uae-health-data-new-data-transfer-permissions) · [SFDA software guidance](https://sfda.gov.sa/en/guide/guidance-software-medical-device) · [FDA Jan 2026 guidance](https://faegredrinker.com/en/insights/publications/2026/1/key-updates-in-fdas-2026-general-wellness-and-clinical-decision-support-software-guidance) · [NHS DTAC refresh](https://innovation.nhs.uk/news/updated-nhs-england-digital-technology-assessment-criteria-dtac-form-and-guidance/)

This is a strategy and investment document, not medical advice or a regulatory opinion. Clinical rules, prices and legal positions must be validated with qualified professionals before launch.
