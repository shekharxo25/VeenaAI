# VeenaAI iOS: master prompt for Claude Code

You are building **VeenaAI**, a native iOS app, from an empty folder to a working, polished build. Work in three stages, in order, and do not skip ahead:

1. **Design** the app and write `DESIGN.md`.
2. **Plan** the product and write `PRD.md`.
3. **Build** the app in SwiftUI, milestone by milestone, against those two files.

Everything you need to know about the product is in this prompt. Where this prompt and your habits disagree, this prompt wins. Where this prompt is silent, choose what Apple's own apps would do.

---

## 0. Before you start

### 0.1 Load the design skills

Several design and engineering skills are installed. Before writing any UI, load and follow these, in this order of authority, if they are available:

1. `swiftui-pro`: modern SwiftUI APIs, performance, maintainability. Use it for every SwiftUI file you write and run its review on each milestone.
2. `apple-design`: fluid, physical motion, springs, gestures, materials, typography.
3. `impeccable`: design direction, craft floor, critique and polish passes. Run `impeccable context` once, follow its directives, and use `polish` and `audit` at the end of each milestone.
4. `emil-design-eng` and `make-interfaces-feel-better`: press states, timing, transitions, tabular numbers, hit areas, the small details.
5. `anti-ui-slop`, `unslop` (heydamir) and `hallmark`: the anti-generic rules. Use their audit and checklist at every milestone review.
6. `ui-ux-pro-max`: accessibility and UX checks (contrast, touch targets, Dynamic Type, navigation).
7. `frontend-design` and `design-taste-frontend`: aesthetic judgment only. Ignore their web-specific build rules; this is a native iOS app.

If a skill is missing, say so in one line and continue with this prompt.

### 0.2 Ground rules

- **Native iOS only.** Swift 6, SwiftUI, iOS 17.0 minimum, iPhone first (iPad runs the iPhone layout). No React Native, Flutter, web views or cross-platform kits.
- **No third-party dependencies without asking me first.** Apple frameworks cover almost everything: SwiftUI, Observation, SwiftData, Swift Charts, Vision, VisionKit, AVFoundation, Speech, PhotosUI, StoreKit 2, HealthKit, UserNotifications, AppIntents, WidgetKit, PDFKit, CryptoKit.
- **Reproducible project.** Generate the Xcode project with XcodeGen (`project.yml`) so it can be rebuilt from the command line. If XcodeGen is not installed, ask before installing it with Homebrew.
- **Build and test from the terminal** with `xcodebuild` and `xcrun simctl`. After every milestone: the build passes with zero warnings, all tests pass, and you take simulator screenshots (`xcrun simctl io booted screenshot`) of every new screen in light mode, dark mode and the largest accessibility text size, then look at them and fix what is wrong before moving on.
- **No secrets in the app.** No API keys in the binary or the repo. Anything that needs a server goes through a backend proxy that I will provide later. Until then, use the local fallbacks described below so the whole app runs offline.
- **Never invent clinical facts.** Nutrient values, thresholds and drug–food rules must come from the sources named here or be marked as unverified sample data (see §7.4). Do not let a language model produce any number a user sees.
- **Stop and ask me** before: adding any dependency, choosing a backend vendor, changing the scope of a milestone, or touching App Store Connect, signing or bundle identifiers beyond a placeholder.

---

## 1. The product

### 1.1 One sentence

VeenaAI is the food tracker for people with more than one chronic illness: before you eat, it checks the meal against every condition and medicine you have and gives one answer, **Go ahead**, **Have less** or **Skip today**, with the condition that decided it and what to eat instead.

### 1.2 Why it exists

Calorie apps were built for weight loss. A person with diabetes, kidney disease and high blood pressure needs carbs, potassium, sodium, phosphorus and protein tracked against limits set by their own lab reports, and their conditions often disagree. The banana her diabetes chart allows, her kidney chart forbids. Most people with one chronic illness have another; no mainstream tracker resolves the conflict.

### 1.3 Who uses it

Design for these four people. Every screen must work for the oldest of them.

| Persona | Who | Core job | Pays? |
|---|---|---|---|
| **Kamla, the patient** | 62, Ahmedabad, type 2 diabetes, kidney disease stage 3b, high blood pressure, on 6 medicines. Reads Hindi and some English, uses WhatsApp and YouTube, large text on her phone | "Tell me what I can eat today, given my last labs, and make it taste good" | Rarely |
| **Priya, the caregiver daughter** | 34, Bengaluru, works full time, manages her mother's reports and prescriptions remotely | "Check this before Mummy eats it; tell me when her potassium is high" | Usually |
| **Sunita, the home cook** | 45, cooks for a household of five that includes her diabetic father-in-law | "One meal the whole family eats, adapted for Papa" | Decides |
| **Arjun, the busy professional** | 48, prediabetes and high blood pressure, already uses a calorie app and a smartwatch | "Turn my lab report into rules and give me the right choice at a work lunch" | Self-pays |

### 1.4 Scope of the first release (public launch, February 2027)

Build for this scope. Build the architecture for the later scope, but do not build its screens yet.

- **Full condition modules:** type 2 diabetes and prediabetes; high blood pressure.
- **Safety layer for every other condition and medicine from day one:** the user can record any condition and medicine; hard-safety rules (drug–food interactions, potassium salt substitutes with kidney disease, allergies, red-flag symptoms) apply to all of them.
- **Kidney disease (including dialysis):** safety rules at launch; the full kidney module (potassium, phosphorus, protein, fluid budgets) ships in April 2027 behind a feature flag. Build it in this project behind `FeatureFlags.kidneyModule`, off by default.
- **Languages:** English and Hindi (Devanagari), switchable in the app independently of the system language.
- **Plans:** Free and Plus at launch. Family and Care exist in code behind flags.
- **Recipe kitchen:** 50 adapted recipes at launch across North Indian and South Indian cooking.
- **Later (architecture only):** cholesterol, obesity, fatty liver (September 2027); heart failure, thyroid, gout, PCOS, anaemia (2028); Gulf and diaspora cuisines; Tamil, Telugu, Bengali, Marathi.

### 1.5 What VeenaAI never does

Never diagnoses, never doses or titrates medicine, never tells someone to stop a medicine, never gives a verdict when conditions conflict and no clinician target exists (it says **Ask first** instead), never shows streaks, points, confetti or upgrade prompts on clinical screens, and never claims to replace a doctor. The doctor's targets always win over defaults.

---

## 2. Stage 1: design. Write `DESIGN.md`

Produce `DESIGN.md` before any code. It must contain the direction, tokens, components, the screen inventory with a spec per screen, motion rules, accessibility rules and the anti-slop checklist below. Then build a `DesignSystem` Swift module and a SwiftUI preview gallery of every component before building screens.

### 2.1 Direction

- **Product:** a food tracker that checks every meal against all of a person's chronic conditions and medicines.
- **Character:** exact, calm, a little warm. Like a good family doctor who also cooks.
- **World:** an Indian steel thali next to a printed lab report, corrected in ballpoint pen.
- **Moments (the only places rich colour and detail live):** Today's plate, and the recipe card with blue pen edits.
- **Signature:** the three verdict shapes, circle, diamond and octagon, used only where a verdict is given.

The app must look like it was designed by a senior iOS designer for this product and no other. It must not look generated.

### 2.2 Colour tokens ("Steel plate")

Define these as an asset catalog with light and dark variants, exposed as `Color` tokens. No literal colours in view code.

| Token | Light | Dark | Use |
|---|---|---|---|
| `ground` | #ECEEEB (steel) | #121413 | App background |
| `surface` | #FFFFFF | #1C1F1E | Grouped lists, cards |
| `surface2` | #F4F5F3 | #252928 | Insets, wells, katoris |
| `ink` | #17191A | #F2F3F1 | Primary text |
| `ink2` | #555C59 | #A7AEAA | Secondary text |
| `ink3` | #7C8380 | #7E8682 | Tertiary, placeholders |
| `rule` | #DCE0DD | #2E3331 | Hairlines |
| `pen` | #2539A6 | #8DA0FF | The one accent: primary actions, selection, the kitchen's edits. Named for a doctor's ballpoint pen |
| `penDeep` | #18246F | #C9D2FF | Pressed state, deep bands |
| `go` text / fill | #17804C / #1E9A5C | #5FD39A / #2FA46B | Go ahead |
| `less` text / fill | #8F5300 / #E19A0C | #F5B94F / #C9860A | Have less |
| `skip` text / fill | #B3261E / #DC3B2E | #FF8A80 / #D9483D | Skip today |
| `ask` | #555C59 | #A7AEAA | Ask first |

Rules: neutrals carry the app; `pen` is rare (primary button, selection, edits); verdict colours appear only with a verdict and always with their shape and word; nothing else gets colour. Every text colour passes WCAG AA (4.5:1) on its background in both modes; check and record the ratios in `DESIGN.md`.

### 2.3 Type

- **Families:** Anek Latin (titles, numbers) and Hind (body text). Both are from Indian foundries and have Devanagari partners: Anek Devanagari and Hind for Hindi. Bundle the font files (OFL licence, from Google Fonts), register them in `Info.plist`, and include the licences.
- **Dynamic Type is mandatory.** Map every style to a `Font.TextStyle` with `relativeTo:` so all text scales to AX5. No fixed font sizes in views.
- **Scale (at the default size):** large title 34 Anek semibold; title 28; title 2 22; headline 17 Hind semibold; body 17 Hind regular; callout 16; subheadline 15; footnote 13; caption 12 (the floor). Numbers use Anek with `.monospacedDigit()`.
- **Weights:** 400 and 500 for text, 600 for titles and the one figure that matters. Nothing at 700 or above.
- **Case:** sentence case everywhere. No all-caps labels, no letter-spaced labels, no italics for emphasis.
- Hindi line height is about 1.2× English; test every screen in Hindi at AX3 and fix clipping.

### 2.4 Layout, spacing and shape

- 4-point grid. Spacing tokens: 4, 8, 12, 16, 20, 24, 32, 40.
- Screen margins 16 (20 on Pro Max). Grouped-list rows minimum 52 tall, text-only rows 44.
- Radii: controls 12, cards 20, sheets use the system's. Nested radius = outer minus padding.
- Touch targets at least 44×44; the main actions on Today and the verdict screen at least 56 tall.
- Use native structure: `NavigationStack`, a `TabView` with four tabs, sheets with detents, grouped `List` and `Form` where they fit. Custom where the product needs it (the plate, the verdict card, the recipe card), native everywhere else.
- Light and dark mode both designed, not inverted.

### 2.5 Iconography

SF Symbols only, one rendering mode (monochrome, using text colours), regular weight beside body text and medium beside semibold. No emoji anywhere in the interface. No sparkle or magic-wand icons for AI features.

### 2.6 The signature components

**Verdict glyphs.** Go ahead = circle with a check, Have less = diamond with a minus, Skip today = octagon with a cross, Ask first = rounded square with a question mark. Draw them as SwiftUI `Shape`s so they scale with Dynamic Type. Each verdict always appears as shape + word + colour together, so it works for colour-blind users and in VoiceOver ("Have less. Decided by kidney health.").

**Today's plate.** The home screen's hero: a steel thali seen from above, drawn in code (concentric circles with a subtle rim highlight, no photos). Up to five katoris (small bowls) sit around the plate, one per nutrient that matters for this person's conditions (for Kamla: carbs, sodium, potassium, protein, fluid). Each katori fills from the bottom as the day's budget is used, in a quiet tint; at 80% it shifts to the `less` tint, over 100% to the `skip` tint. The centre shows the one number that matters most today and its unit. Tapping a katori opens that nutrient's detail. Use `Canvas` or a single `drawingGroup()`-backed view for the plate so it renders in one pass.

**The recipe card.** A printed recipe with the kitchen's edits written over it in ballpoint blue: the original ingredient line struck through in `pen`, the adapted line beneath it in `pen`, and a small caption under it naming the condition it is for ("for kidney health"). Switching a condition off removes its edits with a short cross-fade.

**Range band.** For lab values: a horizontal band showing the person's target range and the reading as a marker. Used on lab results and nutrient details.

**Veena, the guide.** A calm guide voice for explanations and read-aloud. If you draw a character, keep it a stylised, abstract mark (a simple katori-and-steam glyph), never a cartoon person, and hide it completely on Skip today and urgent screens to avoid over-trust.

### 2.7 Motion: smooth, physical, never in the way

- Use SwiftUI springs: `.snappy` for direct manipulation and toggles, `.smooth` (about 0.35 s) for navigation-level changes, `.bouncy` never on clinical screens.
- Every animation is interruptible; no `withAnimation` chains that block input.
- Verdict reveal: the verdict card rises 8 points and fades in with `.smooth`, the glyph scales from 0.9 to 1, plus `sensoryFeedback(.success / .warning / .error)` matched to the verdict. Once, never looped.
- Katoris animate their fill level when a meal is logged (one spring, no bounce).
- Press states: buttons and cards scale to 0.97 with `.snappy` on press. No hover-style lifts.
- Transitions: `matchedGeometryEffect` or `navigationTransition(.zoom)` (iOS 18, with an iOS 17 fallback) from a logged meal to its verdict.
- No looping, shimmering, pulsing or parallax anywhere except a real loading state, and loading states longer than 300 ms show skeleton rows, not spinners in the middle of the screen.
- With Reduce Motion on, replace movement with cross-fades and remove scale effects.

### 2.8 Accessibility (release blockers, not nice-to-haves)

- Every screen works at AX5 text size without truncating essential information; layouts switch from horizontal to vertical stacks at accessibility sizes (`ViewThatFits` or `dynamicTypeSize.isAccessibilitySize`).
- Full VoiceOver labels, values and hints; logical focus order; the plate is exposed as a list of nutrients with their values and states; charts have audio graphs or text summaries.
- Read-aloud of any verdict and explanation in English or Hindi (`AVSpeechSynthesizer`, voice per language).
- Bold Text, Increase Contrast, Reduce Transparency, Smart Invert and Voice Control all tested.
- Minimum 44×44 targets, no gesture-only actions, every swipe action also reachable by a button or menu.

### 2.9 Anti-slop checklist (run on every screen)

No gradients except a tone shift inside one neutral. No glassmorphism except system materials on bars and sheets. No glows, coloured shadows, blobs or decorative illustrations. No emoji, no "✨", no "AI-powered" labels. No purple. No all-caps or letter-spaced labels. No middle-dot-joined metadata. No identical card grids: vary sizes and use grouped lists. No exclamation marks. No greeting headlines ("Welcome back!"); titles name the context ("Today", "Thursday lunch"). No streaks, badges or confetti. Numbers in one format with tabular digits. Copy is plain, specific, sentence case. Template check: if you swapped the name for another health app, would the screen still fit? If yes, push the plate, the verdict shapes and the copy harder.

### 2.10 Copy voice

Plain, warm, short. Written for a 62-year-old reading in her second language. Verbs first on buttons ("Check this meal", "Log it", "Ask Dr Mehta"). Every verdict states its reason in one line and offers a swap ("Have less: half a katori of rajma, boiled twice. Decided by kidney health."). Errors say what happened and what to do. Hindi copy is written natively, not machine-translated word for word; flag every Hindi string for review by a native speaker in `Localizable.xcstrings` comments.

### 2.11 Screen inventory

Write a spec for each screen in `DESIGN.md`: purpose, content, states (empty, loading, error, offline, populated), actions, accessibility notes. Use the prototype as a visual reference if you can open it (https://claude.ai/artifact/F6bkyAevGttmceKn6pzSJ3); if you cannot, this spec is enough.

**Tabs:** Today · Kitchen · Health · Family (name them exactly that; the tab bar uses SF Symbols and text labels).

**A. First run and profile**
1. Welcome: what VeenaAI does in one sentence, language choice (English / हिन्दी) up front, "Get started".
2. Who is this for: "Me" or "Someone I care for" (sets caregiver mode).
3. Conditions: searchable list of common conditions with plain names, multiple selection, "Something else" free text.
4. Medicines: scan a prescription (VisionKit document camera) or type; Indian brand names map to generics (e.g. Glycomet → metformin); confirm each one.
5. Lab reports: scan or import a PDF; extracted values (HbA1c, fasting glucose, creatinine, eGFR, potassium, sodium, phosphorus, LDL, BP readings) shown for confirmation with their dates; nothing is used until the user confirms.
6. Doctor's targets: optional; enter any targets the doctor gave ("Dr Mehta said potassium under 2,000 mg a day"); these override defaults.
7. Food habits: vegetarian / eggetarian / non-vegetarian, Jain, regional cuisine, usual meal times.
8. Your daily budgets: the nutrient budgets VeenaAI derived, each with "why" and the source, editable only within clinician targets.
9. Notifications and caregiver invite: explained before the system prompt.
10. Health data permissions: HealthKit (blood pressure, glucose, weight, steps), explained before the system prompt; optional.

**B. Today**
11. Today: the plate, the next meal prompt, today's logged meals as a grouped list, medicine reminders due, one insight at most.
12. Nutrient detail: one katori opened; budget, used, remaining, what used it, range band if a lab applies.
13. Day summary (evening): how the day went per condition in plain words, no score.
14. Week: trends per nutrient (Swift Charts), with lab results placed on the same timeline.

**C. Log and check (the core loop)**
15. Log sheet (a medium-detent sheet from a persistent "Check a meal" button): photo, voice, barcode or label, restaurant menu, recipe, ask a question, search.
16. Photo capture: camera with a portion guide; on-device dish candidates.
17. Confirm dish and portion: top candidates, portions in household measures (katori, roti, piece, glass), ranges shown when uncertain, one clarifying question when confidence is low.
18. Barcode and label: barcode lookup or label OCR; per-serving nutrients confirmed by the user.
19. Menu scan: photograph a restaurant menu; each dish gets a verdict; best three choices first.
20. Voice log: hold to speak in Hindi or English; transcript shown for confirmation.
21. Search: dish search with Hindi and English names and spelling variants ("rajma", "राजमा", "rajmah").
22. **Verdict:** the glyph, the word, "decided by", the one-line reason, the swap, per-condition breakdown (expandable), ranges and confidence, "Log it", "Swap", "Read aloud", "Ask a doctor". Skip today and Ask first use serious mode: no guide character, no celebration.
23. Swap suggestions: safer alternatives from the same cuisine with their verdicts.
24. Ask first: shown when conditions conflict and no clinician target exists; explains the conflict in one sentence and adds the question to the next doctor visit.

**D. Kitchen (a separate section, not part of logging)**
25. Kitchen home: recipes matched to this person, filtered by cuisine (North Indian, South Indian at launch), meal type and cooking time; every card shows its verdict for this person.
26. Recipe card: the signature component; ingredients with the kitchen's edits in pen, method steps, nutrients per serving against today's budget, serving size, "Cook this" (starts cooking mode), "Add to plan", "Log after cooking".
27. Conditions toggle on the recipe: switch a condition off to see the original line return (for understanding only; the person's own verdict always uses all conditions).
28. Cooking mode: one step per screen, large text, screen kept awake, timers, read-aloud, hands-free next step by voice.
29. Week plan: drag recipes into days; shopping list generated from the plan.
30. Shopping list: grouped by aisle, shareable to WhatsApp as plain text.
31. Family meal: one dish for the household, with each person's portion and swap.

**E. Health**
32. Health home: conditions, medicines, latest labs, doctor's targets, next appointment.
33. Lab result: plain takeaway first, then the range band, history, what it changes in the daily budgets.
34. Lab upload review: extracted values side by side with the scanned page, confirm or correct each.
35. Medicines: list, schedule, reminders, food interactions explained.
36. Medicine detail: generic name, what to know about food, interactions VeenaAI checks.
37. Conditions: list; module status per condition (full module or safety rules only, stated honestly).
38. Doctor visit prep: questions collected from Ask first and the user, recent trends, a one-page PDF (PDFKit) to share or print.
39. Readings: blood pressure and glucose log, from HealthKit or manual.

**F. Family**
40. Family home: people this account looks after, and people who can see this account.
41. Caregiver view of a person: their today, recent verdicts, alerts, without editing their medical data unless allowed.
42. Invite and permissions: what each person can see, granular, revocable, explained in plain words.
43. Alerts: caregiver alerts (e.g. a Skip today meal logged, a high potassium result), with quiet hours.

**G. Account, plans and safety**
44. Plans and paywall: Free vs Plus (Family and Care behind flags), prices from StoreKit, honest comparison, no dark patterns, never shown on clinical screens or during a meal check.
45. Settings: language, text size preview, read-aloud voice, units, quiet hours, notifications.
46. Privacy and data: what is stored where, export all data (JSON and PDF), delete account and data, consent history.
47. About the evidence: where rules come from (guidelines and peer-reviewed research, signed off by specialists), rule version, contact for corrections.
48. Urgent help: red-flag symptoms detected in a question or log ("chest pain", "very low sugar") stop everything and show what to do and whom to call; no verdict, no guide character.
49. Empty, offline and error states for every screen above, designed, not default.
50. Widgets and Live Activity: a small widget showing the plate and next medicine; a lock-screen widget for "Check a meal".

---

## 3. Stage 2: plan. Write `PRD.md`

Write `PRD.md` after `DESIGN.md`. It must include:

1. **Problem, goals and non-goals** (from §1).
2. **Personas and jobs** (from §1.3), with functional, social and emotional jobs.
3. **Scope by release:** February 2027 launch, April 2027 kidney module, later modules (from §1.4).
4. **User stories with Gherkin acceptance criteria** for every screen in §2.11. Format: "As a [persona], I want to [action] so that [outcome]", then Scenario / Given / When / Then. One When and one Then per scenario; split stories that need more. At minimum include:
   - Kamla checks rajma chawal and gets Have less, decided by kidney health, with the swap.
   - A conflict with no clinician target produces Ask first, never a guessed verdict.
   - A potassium salt substitute logged by someone with kidney disease produces Skip today from the hard-safety layer, whatever the other budgets say.
   - Priya sees her mother's Skip today meal as an alert within one minute.
   - A lab report value is not used until the user confirms it.
   - The recipe card removes the kidney edits when the kidney condition is switched off, and restores them when switched on.
   - Urgent-symptom text stops the check and shows urgent help.
   - The app works offline for logging, checking known dishes and recipes.
5. **The rules engine specification** (§5), including its benchmark gate.
6. **Data model** (§6) and **data sources** (§7).
7. **Non-functional requirements:** performance budgets (§8), accessibility (§2.8), privacy and security (§9), localisation, offline behaviour.
8. **Analytics events** (privacy-safe, no health values): onboarding completed, meal checked (verdict type only), swap accepted, recipe cooked, Day-1/7/30 return, paywall viewed, subscription started. Define each event's properties and where it fires.
9. **Safety gates before release:** false-safe rate under 1% (under 0.5% for high-fragility profiles) on the benchmark; zero hard-safety misses; every recipe and adaptation rule signed off by a dietitian; every Hindi string reviewed.
10. **Success metrics for the first 12 months:** Day-30 retention 40%+ in clinic-referred users; 60%+ of active users with two or more conditions; 3,000+ paying subscribers by September 2027; share of weekly active users who save or cook a recipe.
11. **Open questions and risks.**

Use the `user-story`, `jobs-to-be-done` and `roadmap-planning` skills if installed.

---

## 4. Stage 3: build

### 4.1 Architecture

- **App structure:** feature modules as Swift packages inside the repo: `DesignSystem`, `Engine`, `FoodData`, `Profile`, `Logging`, `Kitchen`, `Health`, `Family`, `Plans`, `Platform` (HealthKit, notifications, speech, camera wrappers), `App`.
- **State:** Observation (`@Observable`) view models per screen, injected through the environment; no singletons for mutable state; Swift 6 strict concurrency on, `Sendable` models, actors for the engine cache, OCR and import pipelines.
- **Persistence:** SwiftData for user data (profile, logs, labs, plans), with a versioned schema and migration plan from day one. Bundled read-only food and recipe data in a compact SQLite or JSON file loaded into memory-mapped structures at launch on a background task.
- **Networking:** a `BackendClient` protocol with a `LocalBackend` implementation that works fully offline (deterministic explanations from templates, local search). A `RemoteBackend` stub for the future proxy (explanations, menu parsing, sync). Never call a model API directly from the device.
- **Feature flags:** a local `FeatureFlags` type (kidney module, Family plan, Care plan, Gulf cuisine) readable from a bundled JSON so I can flip them without code changes.
- **Localisation:** String Catalogs (`Localizable.xcstrings`) for English and Hindi, including plurals and number formats; Indian digit grouping (1,00,000) in Hindi and Indian English.
- **Testing:** Swift Testing for the engine and models, XCTest UI tests for the core flows, snapshot tests (record them with your own lightweight helper or ask me before adding a library) for every screen in light, dark and AX5.

### 4.2 Milestones (do them in order; each ends with build, tests, screenshots, a skills review and a short report to me)

1. **Foundation:** XcodeGen project, packages, fonts, colour assets, `DesignSystem` (tokens, typography, verdict glyphs, buttons, rows, range band, plate, recipe card), preview gallery. Review with `impeccable` and `apple-design`.
2. **Engine:** the rules engine (§5) with full unit tests and the benchmark harness. No UI work until the engine's tests pass.
3. **Food and recipe data:** bundled dataset, search with Hindi and English names and variants, portion model in household measures.
4. **First run and profile:** screens 1–10, including VisionKit prescription and lab scanning with on-device Vision OCR and a confirmation step.
5. **Today and the core loop:** screens 11–24. This is the most important milestone; spend the most polish here.
6. **Kitchen:** screens 25–31.
7. **Health:** screens 32–39, including the doctor-visit PDF.
8. **Family:** screens 40–43, with local multi-profile support now and sync later.
9. **Plans, settings, privacy, urgent help:** screens 44–48, StoreKit 2 with a local `.storekit` configuration file.
10. **Widgets, App Intents, polish:** widgets, a "Check a meal" App Intent and shortcut, every empty, offline and error state, Hindi pass, accessibility pass, performance pass (§8), final unslop audit.

### 4.3 Definition of done for every screen

Builds with zero warnings · light, dark and AX5 screenshots reviewed · VoiceOver walkthrough passes · Hindi strings present and fit · empty, loading, offline and error states designed · no hitches when scrolling or opening it (§8) · anti-slop checklist passes · copy follows §2.10.

---

## 5. The rules engine (deterministic; the core IP)

### 5.1 Principle

Rules decide, the language model only explains. The engine is pure Swift, deterministic, versioned and fully unit-tested. The same inputs and the same rule version always give the same output, and every verdict stores the rule version so it can be reproduced later.

### 5.2 Inputs

The person's profile (conditions with stage, medicines as generics, confirmed lab values with dates, clinician targets, diet pattern, allergies), the day's log so far, and the candidate food (dish, portion with uncertainty range, nutrients per portion with sources).

### 5.3 Resolution order (fixed; first decisive step wins)

1. **Hard-safety rules:** drug–food interactions (e.g. grapefruit with certain statins, large vitamin K swings with warfarin, potassium salt substitutes or high-potassium foods with kidney disease plus ACE inhibitors or ARBs), allergies, red-flag symptoms. A hit produces Skip today (or Urgent help for symptoms) regardless of budgets.
2. **Clinician-set targets:** if the doctor set a target for a nutrient, it is the limit.
3. **Most fragile organ first:** when condition defaults conflict and no clinician target exists, the stricter limit of the more fragile organ applies (kidney before heart before metabolic). If the conflict is a true clinical disagreement (e.g. protein: kidney guidance 42–56 g a day vs liver guidance 84–105 g for the same person), return **Ask first**, never a guess.
4. **Condition budgets:** compare the meal plus the day so far against each condition's daily and per-meal budget. Per nutrient: within 80% of the remaining meal allowance is Go ahead, up to 100% is Have less, above is Skip today. The strictest per-condition result wins and becomes "decided by".
5. **Preferences:** diet pattern and cuisine only shape swaps and ordering, never the verdict.

### 5.4 Outputs

`Verdict { kind (goAhead | haveLess | skipToday | askFirst | urgent), decidedBy: [Condition], perCondition: [Condition: kind + nutrient deltas], reasonKey (a localisable template key with parameters, never free text), swaps: [FoodID], confidence: low | medium | high, nutrientRanges, ruleVersion, inputsHash }`.

Explanations are built from `reasonKey` templates in both languages. A future remote model may rephrase them but may never change kind, numbers or swaps; enforce this by passing it only the structured verdict and validating its output against it.

### 5.5 Uncertainty

Portions carry a low–high range. Evaluate the verdict at the high end of the range for safety-relevant nutrients. If the verdict differs between the low and high ends, ask one clarifying question about the portion before answering.

### 5.6 Benchmark gate

Create `EngineBenchmark/` with a JSON format for test cases (profile, food, portion, expected verdict, expected decidedBy) and a test that reports the false-safe rate (expected Skip or Have less but engine said Go ahead) and hard-safety misses. Seed it with at least 60 hand-written cases across Kamla, Arjun and three more profiles. The release gate is a false-safe rate under 1% and zero hard-safety misses; the test fails the build otherwise. Clinical reviewers will replace and expand the cases; make the format easy for non-engineers to edit.

### 5.7 Recipe adaptation

Each recipe stores ingredients in grams and a list of adaptation rules, each tagged with the condition it serves (swap ingredient, change portion, change cooking method such as soaking and boiling twice to reduce potassium, remove an ingredient, add a side). The engine applies the rules for the person's conditions, recomputes nutrients, and returns the verdict and the list of edits that the recipe card draws in pen.

---

## 6. Data model (SwiftData unless noted)

`Person` (name, birth year, sex, language, diet pattern, region, role: self or cared-for) · `Condition` (code, display name key, stage, diagnosed date, module status) · `Medicine` (generic, brand, strength, schedule, interaction tags) · `LabResult` (analyte, value, unit, date, source document, confirmed flag) · `ClinicianTarget` (nutrient, limit or range, period, set by, date) · `Budget` (derived per nutrient per day, with source rule) · `MealLog` (time, items, portions, photo thumbnail reference, verdict snapshot) · `VerdictRecord` (verdict fields from §5.4) · `Food` (bundled, read-only: id, names in English and Hindi with variants, cuisine, nutrients per 100 g with source and verified flag, household portion map) · `Recipe` (bundled: id, cuisine, ingredients, steps, servings, adaptation rules, sign-off reviewer and date) · `Plan` and `ShoppingList` · `CareLink` (caregiver, person, permissions, consent timestamps) · `Reminder` · `DoctorQuestion` · `AuditEvent` (local, for safety review: rule version, inputs hash, verdict).

---

## 7. Data sources

1. **Nutrients:** ICMR-NIN Indian Food Composition Tables 2017 for raw ingredients; the open Indian Nutrient Databank (INDB) for common recipes; USDA FoodData Central for packaged and non-Indian foods. Store the source and the verification state on every value.
2. **Guidelines behind default budgets:** KDIGO 2024 and KDOQI 2020 (kidney), ADA Standards of Care 2026 (diabetes), ICMR-NIN Dietary Guidelines 2024 (India), AHA/ACC and ESC/EAS (blood pressure, lipids), EASL (liver). Put the default budget values in one versioned `rules.json`, each with its source citation, so clinicians can review them.
3. **Medicines:** an Indian brand-to-generic map (start with the 100 most common chronic-care brands as a reviewed JSON file).
4. **Sample data rule:** you cannot verify clinical values yourself. Any value you enter that is not copied from a named source is marked `verified: false`, shown with a visible "sample data" label in debug builds, and excluded from release builds by a build check. Do not present unverified numbers as clinical fact anywhere.

Seed the bundle with 300 common Indian dishes (start with 60 if time runs short) and the 50 launch recipes (North and South Indian), structured so the dietitian team can replace values without code changes.

---

## 8. Performance: it must never feel laggy

### 8.1 Budgets (measure, do not assume)

- Cold launch to the first frame of Today: under 400 ms on iPhone 12; to interactive under 1 s.
- Zero hitches (Instruments Animation Hitches) when scrolling Today, the kitchen, search results and the week view on iPhone 12, and smooth 120 Hz on ProMotion devices.
- A meal check (known dish, on-device) returns its verdict in under 100 ms; search results update within 50 ms of each keystroke.
- Memory under 150 MB in normal use; photo capture and OCR never block the main thread.

### 8.2 How to hit them

- Keep `body` cheap: small, focused views; no heavy work, formatting or sorting inside `body`; precompute in the view model.
- Use `@Observable` so only views reading a changed property update; avoid passing large models through `@Environment` when a value will do.
- Stable, explicit identities in `ForEach`; never `AnyView`; prefer `LazyVStack` or `List` for long content.
- Draw the plate and charts with `Canvas` or Swift Charts; use `drawingGroup()` only on the plate; avoid stacked blurs, masks and shadows.
- Downsample images with ImageIO to display size on a background task; cache thumbnails; never decode full-resolution photos on the main thread.
- Load bundled food data once on a background task at launch and keep it memory-mapped; search with a prebuilt index (prefix and transliteration variants).
- Run Vision OCR, speech and the engine benchmark off the main actor.
- Prefer transform and opacity animations; never animate layout-heavy properties across long lists.
- Profile with Instruments (Time Profiler, SwiftUI, Animation Hitches, Allocations) at milestones 5 and 10, and record the results in `PERFORMANCE.md`.

---

## 9. Privacy, security and compliance

- Health data stays on device by default. Nothing leaves the device without explicit, granular consent; caregiver sharing is per-person and revocable.
- Protect the SwiftData store with Data Protection Complete; lock the app with Face ID or the passcode as an option.
- No ad SDKs, no third-party analytics SDKs; analytics events carry no health values.
- Export all data and delete all data, both from Settings, both working offline.
- India's DPDP Act obligations apply from 13 May 2027: consent notices in English and Hindi, purpose limitation, a grievance contact. Write a `PRIVACY.md` mapping each data type to its purpose, storage and retention.
- App Store: a privacy nutrition label draft in `PRIVACY.md`, HealthKit usage strings that explain why, and a medical-disclaimer screen that is honest without scaring people.
- Positioning is wellness and self-management support, not diagnosis or treatment; avoid any copy that implies the app treats or cures a condition.

---

## 10. Plans and payments

StoreKit 2 with a local `.storekit` file. India: Plus ₹1,999 a year; Family ₹2,999 a year (up to four people, behind a flag); Care ₹9,999 a year with a dietitian review (behind a flag). Global: Plus $59.99 a year, Family $89.99 a year, Care $29.99 a month. Free includes the safety rules, three checks a day, a few kitchen recipes a week and read-aloud. Show prices from StoreKit, never hard-coded. Restore purchases, manage subscription and a clear free-trial statement. Never block safety features (hard-safety rules, urgent help, medicine interactions) behind a paywall.

---

## 11. Reporting back to me

After each milestone, give me: what you built, screenshots (light, dark, AX5, Hindi for the key screens), test results, performance numbers where measured, the skills reviews you ran and what you changed because of them, and anything you need me to decide. Keep it short. Then wait for "continue" before starting the next milestone, unless I have told you to run straight through.

Start now with §0.1 (load the skills), then write `DESIGN.md`.
