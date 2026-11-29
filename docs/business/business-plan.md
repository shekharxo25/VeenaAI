# VeenaAI Business Plan

Nov 19, 2026 · @Shekhar

## Executive summary

VeenaAI is a camera-first app that reads a person's prescriptions and lab reports, then tells them whether the food in front of them is **Safe, Limit or Parhez (avoid)** for their own condition, with a reason and a swap. It starts where the need is sharpest and nobody serves it: Indian families managing chronic kidney disease (CKD) alongside diabetes and hypertension.

- **Problem.** India has 90–101M adults with diabetes, \~315M with hypertension and \~138M with CKD. Diet decides outcomes, yet patients get one printed chart, Western food databases and conflicting advice. About 75% of counselled CKD patients in one Indian study still broke their diet and fluid limits.
- **Gap.** No funded Indian app covers renal diets. Lab-report readers (PharmEasy Swasth.AI, ChatGPT Health) and food scanners (Kidney Lens, Fig) exist separately. Nobody links a patient's own lab trend to a verdict on Indian home food, packets and delivery menus, across several conditions at once.
- **Product.** Scan a thali, a packet or a Swiggy menu; get a per-dish verdict against personal nutrient limits (potassium, phosphorus, sodium, fluid, carbs, protein); get condition-safe recipes. Sister Veena, a caring nurse character, explains every answer. The app remembers each report and tightens or relaxes guidance as labs change.
- **Model.** A B2C front door (freemium, family plans bought by adult children) feeding **B2B2C revenue**: pharma patient-support programmes, dialysis chains, labs and insurers pay per enrolled patient. This mirrors how Omada, Virta and Hinge reached 66–81% gross margins.
- **Market.** India TAM ₹52,500 crore (~~$6.3B); serviceable market ₹6,750 crore (~~$0.8B) among \~45M affluent chronic patients; year-5 target \~0.97M users and ₹201 crore revenue.
- **Ask.** $500K pre-seed for 15–18 months: a WhatsApp concierge pilot, the Android MVP, one dialysis-centre pilot and DPDP-ready data handling before 13 May 2027.

## Problem and founder story

People with chronic disease make dozens of food decisions a day, and almost none of them are informed by their own lab values. That is the decision-intelligence gap VeenaAI closes.

**The burden is large and overlapping.** ICMR-INDIAB counts 101M Indians with diabetes, 136M with prediabetes and 315M with hypertension ([ThePrint](https://theprint.in/health/11-indians-diabetic-36-have-hypertension-says-pan-india-lancet-study-on-lifestyle-diseases/1618233)). The IDF Atlas 2025 puts adult diabetes at 89.8M, 43% undiagnosed ([Medical Dialogues](https://medicaldialogues.in/diabetes-endocrinology/news/international-diabetes-federation-releases-diabetes-atlas-11th-edition-2025-top-10-key-takeaways-from-india-146394)). GBD 2023 estimates \~138M CKD cases, second only to China ([The Week](https://www.theweek.in/news/health/2025/11/18/india-ranks-second-globally-in-chronic-kidney-disease-what-the-lancet-study-reveals.html)). About 38.6% of adults have fatty liver ([MedTech Spectrum](https://www.medtechspectrum.com/news/1/25877/indias-silent-liver-health-crisis-new-data-points-to-urgent-need-for-screening-and-prevention.html)).

**Diet advice does not reach the plate.**

- India has about 2,600 nephrologists, 1.9 per million people, and no reliable count of renal dietitians ([MedBound Times](https://www.medboundtimes.com/medicine/world-kidney-day-2026-dialysis-access-cost-kidney-care-india)).
- Indian guidance says restrictions should follow CKD stage and current labs, not blanket bans; myths like "avoid all dal" cause protein malnutrition ([Sinha & Prasad, Indian J Nephrol 2025](https://indianjnephrol.org/how-to-give-dietary-advice-to-patients-with-kidney-disease/)).
- Hidden risks are invisible on packs: rock salt and "low-sodium" salts are high in potassium, and phosphate additives are almost fully absorbed. Indian labels do not have to list potassium or phosphorus.
- A dialysis patient writing in the same journal describes a pre-printed chart that was never personalised and eating that felt like punishment ([Shah, IJN 2025](https://indianjnephrol.org/nutritional-advice-for-dialysis-patients-a-patients-perspective)).
- Structured diet education works: a Karnataka trial of 250 haemodialysis patients significantly lowered serum potassium and sodium ([Progress in Nutrition 2023](https://mattioli1885journals.com/index.php/progressinnutrition/article/view/13198)).

**The money is spent, the guidance is missing.** Out-of-pocket spending is still 39.4% of India's health spend ([ThePrint, NHA 2021-22](https://theprint.in/health/govt-health-spends-climb-to-1-84-of-gdp-as-out-of-pocket-spending-dips-show-govt-estimates-for-fy22/2284718)). Private dialysis costs ₹2,500–4,000 a session, about ₹4–5 lakh a year, and only \~35% of patients are insured. A single avoidable hyperkalaemia admission costs more than years of an app.

**Why this founder.** The idea comes from the founder's mother, who has CKD and is about to start dialysis. Every meal at home has become a question nobody can answer quickly: is this dal, this fruit, this restaurant order safe for her today? VeenaAI is built to answer that question for every family living it.

## Customers and jobs-to-be-done

The buyer and the user are often different people: an adult child pays and sets up, an older parent eats. Design and pricing serve both.

| Persona | Who | Core job | Biggest pain | Pays? |
| --- | --- | --- | --- | --- |
| **Priya, the caregiver** (primary buyer) | 34, works in a metro, manages her mother's dialysis diet by phone | Make sure Amma eats safely without being there for every meal | Calls home at 8 pm to ask what was cooked; cannot judge it | Yes: family plan |
| **Kamla, the patient** | 62, CKD stage 4 + type 2 diabetes + hypertension, Hindi-first, cooks at home | Eat food she enjoys without landing in hospital | Banned-food lists that make eating feel like punishment | Through family or sponsor |
| **Rakesh, the busy professional** | 45, diabetes + hypertension + fatty liver, travels, eats out, wears a smartwatch | Make the best choice on the menu in front of him, fast | No time to track; generic advice he ignores | Yes: Plus plan |
| **Dr. Rao and the renal dietitian** (channel) | Nephrologist with 40+ patients a day; dietitian with 10 minutes per patient | Patients who follow the plan between visits | No visibility between visits; repeats the same advice | Refers; clinic tools later |

**Job statements (JTBD format)**

1. When I am about to eat something and I am not sure it suits my kidneys, I want a specific yes, how much, or no for my own labs, so I do not end up in hospital with high potassium.
2. When my parent's new lab report arrives, I want to know what changes at the dinner table this week, so I can act before the next doctor visit.
3. When I order in or eat out, I want the safest dish on this menu, so I can join my family without guilt.
4. When I feel deprived, I want a recipe I would actually cook within my limits, so I stick with the diet for months, not days.

**Pains to remove:** one printed chart that never changes; conflicting advice from doctors, relatives, WhatsApp and YouTube; Western food databases with no Indian dishes; no potassium or phosphorus on Indian labels; fear and guilt; carer burden (68.6% of dialysis caregivers in a Sikkim study reported burden).

**Gains to create:** confidence at every meal; fewer emergency visits; food that tastes good; a clear summary to show the doctor; a family that shares the work.

**Discovery plan (first 8 weeks, before code)**

- [ ] 30 interviews: 15 caregivers, 10 patients across CKD, diabetes and liver, 5 clinicians (2 nephrologists, 2 renal dietitians, 1 endocrinologist).
- [ ] Concierge pilot: 50 families send meal photos on WhatsApp; the founder and a renal dietitian reply with a verdict within 15 minutes, using a spreadsheet of IFCT values.
- [ ] Measure: photos per family per week, share of verdicts followed, labs at week 0 and week 8 where available.
- [ ] Pre-sell a ₹499 founding-family plan to test willingness to pay.
- [ ] Riskiest assumptions to kill early: families will photograph food before eating; caregivers will pay; clinicians will refer.

**Pass criteria to start the build:** at least 60% of families still sending photos in week 4, at least 20% pre-paying, and at least 2 clinicians willing to refer patients.

## Product

VeenaAI is a mobile-first Android app (iOS second) plus a WhatsApp companion, because Indian families already send food photos on WhatsApp. The camera is the main input; typing is the fallback.

**The core loop**

1. **Set up once.** Pick conditions, then photograph a prescription and the latest lab report (or pull them from ABHA). The app extracts conditions, medicines and lab values, and the user confirms each one. Daily limits come from the doctor's instructions where given, otherwise from clinician-approved guideline defaults the user is asked to confirm with their care team.
2. **Scan before eating.** Three modes: **Meal** (a thali or plate), **Label** (a packet's nutrition panel and ingredient list, including hidden "phos" additives and potassium salts), **Menu** (a restaurant card or a Swiggy/Zomato screenshot).
3. **Get a verdict per dish.** Safe, Limit (with a portion in katoris or rotis) or Parhez, each with one reason and one swap, plus what the meal does to today's potassium, phosphorus, sodium, fluid, carb and protein budgets.
4. **Cook within limits.** Recipes generated from what is in the kitchen and checked against limits before they are shown, including Indian techniques like leaching potatoes.
5. **Learn over time.** Every new report updates the user's record. If potassium stays high across three reports, the app flags high-potassium foods more firmly and prepares a summary for the doctor.

**Feature scope by release**

| Release | What ships | Conditions | Languages |
| --- | --- | --- | --- |
| v1 MVP (Android) | Report and prescription reading with confirmation; Meal and Label scan; verdicts and swaps; daily nutrient meters; family profiles; WhatsApp photo check | CKD 3–5 and dialysis, type 2 diabetes, hypertension | English, Hindi |
| v2 | Menu scan; recipe engine; lab trends and adaptive strictness; dialysis-day mode (fluids, weight between sessions); Health Connect and HealthKit; doctor summary PDF; iOS | + fatty liver, gallbladder, heart failure | + Gujarati, Marathi, Tamil |
| v3 | ABDM record pull; CGM and smart-ring sync; clinician dashboard; dietitian marketplace; voice-first mode for older users | + COPD, post-transplant | 10 Indian languages |

**Sister Veena.** The app's character is a 52-year-old retired ward nurse, called "Sister" as Indian patients call nurses. She explains, reassures and suggests swaps; she never sets doses or overrides the doctor, and she steps aside on emergency screens. The full character sheet, voice rules and six expressions are on the design canvas.

**What the app is not:** not a calorie counter, not a weight-loss app, not a diagnosis tool, and not a supplement shop.

## Market sizing: TAM, SAM, SOM

India alone is a \~$6.3B opportunity at consumer prices, of which \~$0.8B is reachable in the affluent, smartphone-first segment; the year-5 plan captures about 3% of that.

| Layer | Who | People | Value at ₹1,500 per person per year |
| --- | --- | --- | --- |
| **TAM**, India | Adults with at least one target condition (diabetes, hypertension, CKD, fatty liver, heart), de-duplicated | 300–400M | ₹45,000–60,000 crore (\~$5.4–7.2B) |
| **SAM**, India | Those patients inside "India 1", the \~130–140M consuming class, plus dialysis families | 40–50M | ₹6,000–7,500 crore (\~$0.7–0.9B) |
| **SOM**, year 5 (2031) | Paying B2C users plus sponsored B2B2C patients | \~0.97M | ₹201 crore revenue (\~$24M) |
| **Global TAM** (context) | Adults with diabetes worldwide (IDF 2025); CKD affects 14.2% of adults | 589M diabetes | Digital diabetes management \~$18.3B in 2025 |

**Method and sources**

- Disease counts: ICMR-INDIAB (diabetes 101M, hypertension 315M), IDF Atlas 2025, GBD 2023 CKD (\~138M). These overlap heavily, so they are not added; most CKD and fatty-liver patients also have diabetes, hypertension or obesity. The de-duplicated 300–400M range is our estimate.
- Serviceable filter: Blume's Indus Valley Report 2025 sizes India 1 at \~10% of the population, driving two-thirds of discretionary spend ([Business Standard](https://business-standard.com/india-news/india-wealth-gap-consumption-study-2025-blume-125022800468_1.html)). Metabolic disease is more common in urban, wealthier groups, so we apply adult rates to \~100M adults in India 1.
- Price anchor: ₹1,500 a year sits between HealthifyMe's AI-only plan (~~₹2,499 a year) and what mass-market patients spend on diabetes care (~~$110 a year per patient, IDF).
- Reference markets: India digital diabetes management \~$650M in 2025 rising to \~$1.9B by 2034 ([IMARC](https://www.imarcgroup.com/india-digital-diabetes-management-market)); India dialysis services $5.4B in 2025 ([IMARC](https://www.imarcgroup.com/india-dialysis-market)); global digital therapeutics \~$9.7B in 2025 ([Precedence via GlobeNewswire](https://rss.globenewswire.com/news-release/2025/10/07/3162721/0/en/Digital-Therapeutics-Market-Size-to-Lead-USD-56-76-Bn-by-2034-Driven-by-Digital-Therapeutics-Cost-Control-and-Chronic-Disease-Prevalence.html)). Vendor estimates differ by 2–5x; treat them as context, not inputs.

**The beachhead inside the SAM.** CKD stage 3–5 and dialysis families are small in number but have the strictest diets, the most frequent lab reports and the highest spend. India had \~175,000 people on chronic dialysis in 2018, and the national dialysis programme served 4.53 lakh patients in FY2023-24. A ₹200–500 monthly plan is under 5% of what these families already spend on dialysis.

## Competition and positioning

No scaled player combines all three pieces: reading the patient's own reports, multi-condition nutrient rules including kidney limits, and verdicts on Indian food. Each piece exists somewhere; the combination does not.

| Player | What it does | Reads your labs? | CKD / renal limits? | Indian food? | Model and price |
| --- | --- | --- | --- | --- | --- |
| [Healthify](https://inc42.com/buzz/khosla-ventures-backed-healthify-merges-with-us-based-berry-street/) | Calorie and photo logging, AI coach Ria, GLP-1 companion (HealthifyRx) | Partly | No | Strongest database | B2C, \~₹2,499/yr AI plan; merged with US-based Berry Street in Aug 2026 and now US-focused |
| Sugar.fit, Fitterfly, BeatO | Diabetes programmes with coaches, CGMs, glucometers | Sugar and HbA1c | No | Yes | B2C programmes; Sugar.fit FY25 revenue ₹66.5 Cr, loss ₹42 Cr |
| Ultrahuman | CGM and ring with metabolic insights | Glucose only | No | Partly | Hardware-led; FY25 revenue ₹565 Cr, profitable |
| [PharmEasy Swasth.AI](https://pharmeasy.in/blog/introducing-swasth-ai-your-personal-ai-assistant-for-smarter-health-insights-on-lab-reports/) | Free WhatsApp bot explaining lab reports in English and Hindi | Yes | No, generic tips | n/a | Free, drives pharmacy and lab sales |
| [Bioscript](https://play.google.com/store/apps/details?id=com.bioscript.ai) | Lab report to restaurant-dish verdicts | Yes | Not stated | Yes | Closest analogue; \~50 downloads |
| [Kidney Lens](https://apps.apple.com/app/id6788352758) and other US renal apps | Photo estimates of potassium, phosphorus, sodium | No, user types targets | Yes | No (USDA data) | $59.99/yr |
| Fig | Green/yellow/red verdicts for 2,800+ restrictions | No | No | No | \~$40/yr, US only |
| ChatGPT Health, Google's Gemini coach | General assistants that read records and labs | Yes | Generic | Generic | Free or $9.99/month |

Sources: competitor research notes, Nov 2026; financials as reported by Entrackr and Inc42.

**Positioning statement.** For Indian families managing kidney disease, diabetes and hypertension together, VeenaAI is the care companion that turns your own prescription and lab trend into a clear yes, how much, or no for the food in front of you. Unlike calorie apps or general AI assistants, it knows Indian food, it knows kidney limits, and it remembers your reports.

**Why we can win (moats, in the order they form)**

1. **Clinician-signed multimorbidity rules.** Kidney, diabetes and heart limits often conflict (protein goes down before dialysis and up on it). A versioned rules engine reviewed by nephrologists and dietitians is slow to copy and is what makes verdicts trustworthy.
2. **Indian dish graph.** Nutrients per dish by region and cooking method (leached, pressure-cooked, fried), built from IFCT 2017 and our own recipe data. Generic photo logging is already a commodity; Indian renal-grade nutrient data is not.
3. **Longitudinal record per family.** Every report and meal makes the next verdict better; leaving means losing that history.
4. **Partner contracts.** Dialysis chains, labs and pharma programmes are slow to sign and slow to switch.
5. **Trust brand.** Sister Veena and a caregiver-first design for older, Hindi-first users. Our research found no chronic-care nutrition app using a guardian or nurse character.

## Business model: B2B2C with a B2C front door

VeenaAI is a **B2B2C** company with a **B2C** front door. Families find, use and often pay for the app directly; most revenue at scale comes from sponsors who pay per enrolled patient.

&#91;embedded content: business model · 5 payer types, 2 user groups\]

Prices on the left are planning assumptions to validate in pilots, not quotes.

| Model | What it would mean for VeenaAI | Decision | When |
| --- | --- | --- | --- |
| **B2C** | Patients and caregivers download the app, use it free, upgrade to a paid plan | **Yes: the front door.** Builds the brand, the data and the engagement proof that sponsors buy | From launch |
| **D2C** | Selling our own products direct: renal-safe ready meals, low-potassium masalas, home test kits | **Not now.** Inventory and a conflict of interest with neutral verdicts. Revisit after year 3, only through partners | Year 3+ |
| **B2B** | Selling software for a business's own use: a clinician dashboard, the nutrition engine as an API | **Yes, secondary.** Small revenue, strong channel into clinics | Year 2 |
| **B2B2C** | A business pays so its patients get VeenaAI: pharma patient-support programmes, dialysis chains, labs, insurers | **Core revenue.** Low acquisition cost, high-need users, proven model abroad | First pilot in year 1 |
| **B2B2B2C** | Engine → wellness platform (Ekincare, MediBuddy) → employer → employee | **Yes, later,** as a white-label chronic-care module; margin is shared | Year 3 |
| **B2B2B2B2C** | Engine → TPA or reinsurer → insurer → employer → employee | **No.** Each layer takes margin and distance from the patient kills engagement | Not planned |

**Why not pure B2C.** Indian consumer apps earn far less per install than the global norm: 14-day revenue per install in India and South-East Asia is $0.06–0.09, against a $0.44 median for Health & Fitness apps globally ([RevenueCat 2025](https://www.revenuecat.com/state-of-subscription-apps-2025/)). Sugar.fit's FY25 loss was 63% of revenue. The US companies that work are paid by employers and payers: Omada reached $260M revenue and 66% gross margin in FY25 ([BioSpace](https://www.biospace.com/press-releases/omada-health-reports-fourth-quarter-and-full-year-2025-results)); Hinge Health charges only for engaged members at \~81% gross margin ([Sacra](https://sacra.com/c/hinge-health)); Virta puts fees at risk on outcomes ([Virta](https://www.virtahealth.com/press/virta-health-surpasses-160m-in-annualized-revenue)).

**Why sponsors will pay in India now.** Semaglutide went off patent in India in 2026, so generic makers compete on services, not price alone ([Business Today](https://www.businesstoday.in/industry/pharma/story/type-2-diabetes-as-semaglutide-goes-off-patent-drugmakers-compete-on-differentiation-not-just-price-518188-2026-02-26)); Novo Nordisk and Healthify already run an AI patient-support programme ([Storyboard18](https://www.storyboard18.com/brand-marketing/novo-nordisk-india-and-healthify-launch-ai-driven-support-programme-for-obesity-care-85277.htm)). NephroPlus alone runs 500+ dialysis clinics and 3.3M treatments a year with no visible consumer diet product ([Kotak Neo](https://www.kotakneo.com/news/market-news/nephroplus-ipo-details-price-band-investor-outlook/)), so a few contracts reach thousands of high-need patients. Aditya Birla Health Insurance already pays premiums back for healthy behaviour ([ABHI](https://www.adityabirlahealthinsurance.com/health-insurance/active-health-enhanced-insurance)).

## Revenue model, pricing and unit economics

Five revenue streams, introduced in order of how soon they can be proven. A paying family contributes about ₹1,600 over its lifetime and a sponsored patient about ₹1,080 a year, both after AI and app-store costs.

**Consumer plans (B2C)**

| Plan | Price | What it includes |
| --- | --- | --- |
| Free | ₹0 | 3 scans a day, 1 profile, 1 report read a month, Safe / Limit / Parhez verdicts |
| Veena Plus | ₹199 a month or ₹1,499 a year | Unlimited scans, recipes, all reports and trends, wearable sync, WhatsApp checks |
| Veena Family | ₹2,499 a year | Plus for up to 4 profiles, caregiver view and alerts, shared kitchen plan |
| Veena Care | ₹999 a month or ₹9,999 a year | Family plus a monthly call with a renal or diabetes dietitian and dietitian review of flagged verdicts |

Annual plans are the default: in RevenueCat's 2025 data, 44% of yearly subscribers renew against 17% of monthly ones. Payments run on UPI Autopay; RBI's 2026 e-mandate rules allow recurring debits up to ₹15,000 without an OTP ([Business Today](https://www.businesstoday.in/personal-finance/news/story/rbi-caps-recurring-payments-at-rs15000-without-otp-under-new-e-mandate-framework-526759-2026-04-21)).

**Sponsor and business revenue**

| Stream | Buyer | Pricing assumption | First contract target |
| --- | --- | --- | --- |
| Patient-support programmes | Generic semaglutide makers; renal, diabetes and cardiac brands | ₹150–300 per enrolled patient a month | Q2 2028 |
| Dialysis and hospital programmes | Dialysis chains, nephrology clinics | ₹100–200 per patient a month, or bundled into the dialysis package | Pilot Q3 2027, paid Q1 2028 |
| Lab "report to plate" | Diagnostic labs | ₹20–50 per report, or revenue share on upgrades | Q4 2027 |
| Insurer and employer modules | Health insurers, wellness platforms | ₹30–80 per engaged member a month; part of the fee tied to outcomes later | 2029 |
| Clinic dashboard and API (B2B) | Nephrologists, dietitians, other health apps | ₹1,500–3,000 per clinician a month; per-call API fees | 2028 |

**What we will not sell:** placements inside verdicts, ads, or user data. De-identified research partnerships happen only with separate, explicit consent and are not a revenue pillar.

**Unit economics (planning assumptions)**

| Item | Veena Plus user | Sponsored patient |
| --- | --- | --- |
| Annual price | ₹1,499 | ₹1,500 (₹125 a month) |
| App-store fee | \~20% (Google still charges 11–26% under user-choice billing) | None |
| AI and infrastructure | \~₹25 per active user a month | \~₹25 a month, plus \~₹10 support |
| Annual contribution | \~₹900 | \~₹1,080 |
| Expected lifetime | \~1.8 years (44% yearly renewal) | Contract length, typically 12 months |
| Lifetime contribution | \~₹1,600 | \~₹1,080 a year |
| Acquisition cost | ₹600–1,000 per payer (assumption) | Paid by the sponsor's channel |
| LTV to CAC | 1.6–2.7 | Not applicable |

The AI cost assumes a scan costs a fraction of a rupee on small vision models with caching, since Indian households repeat most dishes weekly. For reference, Passio's public nutrition API prices a photo log at \~5,900 tokens, about $1.30 a user a month at three scans a day on its top plan ([Passio](https://www.passio.ai/cost-breakdown)). Keeping AI cost near ₹25 is a core engineering goal. Blended gross margin is planned to rise from 45% in 2027 to 70% by 2031, in line with Omada (66%) and Hinge (\~81%).

## Go-to-market

Win the kidney-care families first, through the places they already spend hours each week, then sell their engagement to sponsors.

**Beachhead:** CKD stage 3–5 and dialysis patients, most of whom also have diabetes or hypertension, and their caregivers, in 3–4 metro and tier-1 cities. Dialysis patients sit in a chair for about four hours, two or three times a week: time to onboard, scan lunch and talk to a dietitian.

**Channels, in order of launch**

1. **Dialysis centres and nephrology clinics.** A QR card at each chair and a 2-minute onboarding by centre staff. Start with 2–3 independent centres, then approach a chain such as NephroPlus with pilot data.
2. **Caregiver communities.** Kidney patient support groups, WhatsApp groups and NKF India events, led by the founder's own story.
3. **Vernacular short video.** A Hindi and Gujarati series answering "Kya khaun?" ("What can I eat?") for one food per episode, with Sister Veena as the presenter. The content is the top of the funnel and the training data for common questions.
4. **WhatsApp first touch.** Anyone can send a food photo to the VeenaAI WhatsApp number and get a verdict; the app is the upgrade for memory, family profiles and trends.
5. **Lab partners.** A "See what this means for your plate" link on the report a lab sends on WhatsApp.
6. **Pharma and insurer programmes** once there are 6 months of engagement and lab-trend data to show.

**Launch metrics that matter to sponsors**

- Weekly scanning families, and the share of verdicts followed.
- Day-30 and day-90 retention (targets: 35% and 25%).
- Lab movement in the beachhead: serum potassium, phosphorus and HbA1c across consecutive reports, and fewer readings in the danger range.
- Clinician referrals per centre per month.

**Expansion order:** liver, heart and diabetes-only users in India (2028), employer and insurer modules (2029), then the Gulf states with large South Asian populations, the UK, and the US through dietitian-led, insurance-billed care similar to Berry Street (2029–2031).

## Regulation, privacy and clinical safety

Launch as an education and tracking tool that explains limits set by the patient's care team, build data handling to India's May 2027 standard from day one, and prepare quality systems for medical-device rules before they bite.

| Area | Rule and status (Nov 2026) | What VeenaAI does |
| --- | --- | --- |
| Data protection, India | DPDP Rules notified 13 Nov 2025; consent managers live 13 Nov 2026; notice, consent, children's data, user rights, 72-hour breach reporting and penalties up to ₹250 crore apply from **13 May 2027** ([AZB & Partners](https://www.azbpartners.com/bank/update-indias-digital-personal-data-protection-framework-comes-into-effect/)) | Consent per purpose, data stored in India, no advertising SDKs, deletion on request, breach runbook; no users under 18 at launch |
| Medical-device software, India | CDSCO draft guidance on medical device software, 21 Oct 2025, still a draft; wellness apps excluded, apps that analyse medical conditions included; risk classes A–D ([Cyril Amarchand Mangaldas](https://corporate.cyrilamarchandblogs.com/2026/01/medical-device-as-software-has-cdsco-guidance-changed-the-rules/)) | Diet verdicts sit in a grey zone. Claims stay educational; start ISO 13485 and ISO 14971 processes by 2028 to be ready for Class A/B registration |
| Health records, India | ABDM: 93.95 crore ABHA IDs and 105 crore linked records as of July 2026 ([Indian Pharma Post](https://www.indianpharmapost.com/policy/ayushman-bharat-digital-mission-crosses-9395-crore-abha-ids-20877)) | Certify as a personal health record app (v3) to pull reports with consent, alongside photo upload |
| Food labels, India | Potassium and phosphorus are not mandatory on labels; FSSAI's front-of-pack warnings were still a proposal in Aug 2026 ([LiveLaw](https://www.livelaw.in/top-stories/after-supreme-court-rap-fssai-proposes-pictorial-front-of-pack-warning-labels-for-packaged-foods-high-in-sugar-salt-fat-547714)) | Read the back-of-pack panel and ingredient list; infer potassium salts and phosphate additives; show confidence |
| United States | FDA's General Wellness and Clinical Decision Support guidances updated 6 Jan 2026; the decision-support carve-out still assumes a clinician user ([Faegre Drinker](https://faegredrinker.com/en/insights/publications/2026/1/key-updates-in-fdas-2026-general-wellness-and-clinical-decision-support-software-guidance)). The FTC Health Breach Notification Rule covers health apps; unauthorised sharing counts as a breach ([FTC](https://www.ftc.gov/business-guidance/resources/complying-ftcs-health-breach-notification-rule-0)) | Enter through FDA's enforcement-discretion space for chronic-disease self-management apps, or via a dietitian-led, clinician-facing product |
| EU and UK | EU MDR Rule 11 makes most decision-informing software Class IIa; AI Act high-risk duties for device-embedded AI move to Aug 2028 under the May 2026 omnibus deal | Wellness and education framing until a Class IIa route is funded |

**Claims we make:** "helps you follow the diet your doctor or dietitian set", "explains what is in your food", "tracks your intake against your targets", with the basis shown for every verdict.

**Claims we never make:** diagnosing or staging disease, slowing CKD or preventing dialysis, setting or changing doses of insulin, fluid or medicine.

**Clinical safety by design**

- Nutrient values come from food databases, never from the language model.
- Rules are versioned, cited (KDIGO 2024, KDOQI 2020, ADA Standards, ICMR-NIN 2024, EASL) and signed off by a clinical advisory board.
- Low confidence in a dish or portion defaults to Limit and asks the user, never to Safe.
- Critical lab values trigger a plain alert to call the doctor or 108, with no character and no food advice.
- An internal benchmark of \~500 weighed Indian dishes with dietitian verdicts tracks the **false-Safe rate** separately; the release gate is under 1%.
- Dietitians review a sample of verdicts every week and every case a user disputes.

## Risks and mitigations

The two risks that could end the company are a wrong "Safe" verdict and families who will not pay; both are tested before the main build.

| Risk | Why it matters | Mitigation |
| --- | --- | --- |
| A wrong "Safe" verdict harms a patient | Trust and legal exposure in one event | Database-only nutrients, signed rules, low confidence defaults to Limit, false-Safe gate under 1%, dietitian review, critical-value alerts |
| Portion estimates are inaccurate | Vision models misjudged food weight by \~37% on average in a 2026 study ([arXiv](https://arxiv.org/html/2604.06352)) | Household measures (katori, roti) the user confirms; ranges with confidence; margins built into limits |
| Handwritten prescriptions misread | The best Indian study read medicine names and doses with \~82% accuracy | Every extracted item confirmed by the user; unclear items flagged for the care team |
| Families will not pay | India's 14-day revenue per install is a fraction of global norms | Sponsor revenue as the core; caregiver-bought family plans; WhatsApp concierge test before the build |
| Regulators reclassify the app as a device | CDSCO guidance is a draft; diet verdicts are a grey zone | Educational claims, care-team-set limits, ISO 13485/14971 readiness from 2028, regulatory advisor on the board |
| Big Tech or Healthify adds kidney features | Generic AI photo logging is already a commodity | Depth over breadth: renal-grade Indian dish data, multimorbidity rules, sponsor contracts, the trust of the Veena brand |
| Older users struggle with the app | Only 8.7% of older rural outpatients in one Mysuru study had an internet smartphone | Caregiver-first setup, WhatsApp and voice, 18 px type, Hindi and regional languages |
| B2B sales cycles run long | Pharma and insurers can take 6–12 months to sign | Start with independent dialysis centres and labs; fund 18 months of runway |
| Data breach | DPDP penalties up to ₹250 crore; reputational damage | Encryption, India data residency, no ad SDKs, annual audit, breach runbook |
| Solo founder | Investors discount single-founder teams | Recruit a technical co-founder and a clinical co-founder or lead advisor before the seed round |
