# VeenaAI iOS: design

Status: design v2, for the February 2027 launch build. Supersedes the 45-screen v1 canvas.
Owner: founder. Reviewers still needed: a dietitian, a nephrologist or diabetologist, a native Hindi copy editor.
Platform: native iOS, Swift 6, SwiftUI, iOS 17.0 minimum, designed against the current iOS look (Liquid Glass bars and sheets) with fallbacks. iPhone first; iPad and the inner display of iPhone Duo run the iPhone layout at a readable width.

This file is the source of truth for every screen, the `DesignSystem` Swift package and its preview gallery. Where it and the master prompt disagree, this file records why (section 0.3). Where both are silent, do what Apple's own apps do.

All nutrient values, lab values, limits and medicine rules shown in this file and on the design boards are **illustrative sample data**. None of them is clinical fact, and none may ship until the dietitian and clinical reviewers replace them (master prompt §7.4).

---

## Contents

0. Inputs, decisions and changes to the brief
1. Direction
2. Principles
3. Colour
4. Type
5. Layout, spacing and shape
6. Iconography
7. Signature components
8. Component library
9. Motion
10. Haptics and sound
11. Accessibility
12. Copy voice and Hindi
13. First run: the onboarding worksheet (FLOW)
14. Permissions and notifications (NOTIFY)
15. Rhythm: the streak, rebuilt for chronic illness (STREAK)
16. Screen inventory and specs
17. Widgets, Live Activity and App Intents
18. Anti-slop checklist
19. Definition of done
20. Open decisions for the founder

---

## 0. Inputs, decisions and changes to the brief

### 0.1 Inputs used

| Input | What it contributed |
|---|---|
| VeenaAI master prompt (§0 to §11) | Product, personas, scope, tokens, type, signature components, the 50-screen inventory, rules engine, safety rules |
| FLOW (buildercult carousel) | The onboarding worksheet: every screen lists what the person gets; first screen sells the outcome; give before you ask; every question changes something; plans after the first win |
| NOTIFY (buildercult carousel) | Ask for each permission at the moment the feature is used; our own screen before every system prompt; notifications get Continue and Not now; other permissions get one Continue button and no cancel, never the word Allow |
| STREAK (buildercult carousel) | The three-question filter; one small action counts; forgiveness first; notify only when at risk with messages that never repeat back to back; no points, badges or leaderboards; ship behind a flag for half of new users and judge it on day 7 |
| frontend-design skill (uploaded) | Ground every choice in the subject's own world; spend boldness in one place; copy is design material |
| v1 canvas (claude.ai/artifact/F6bkyAevGttmceKn6pzSJ3) | Evidence of what to keep (plate idea, verdict shapes, honest copy) and what to fix (see 0.3) |
| Design skills | impeccable, apple-design, anti-ui-slop, ui-ux-pro-max, make-interfaces-feel-better, emil-design-eng, swiftui-pro, frontend-design. Only each skill's core file is installed in this environment; their reference folders are missing. `unslop` (heydamir) and `hallmark` are not installed |
| pixlpin.com | Not reachable from the design environment (network policy). The motion system draws instead on Wispr Flow's published voice-interface approach: a small recorder pill that shows live audio level and turns speech into finished text almost instantly |

### 0.2 What was wrong with v1, and what v2 does instead

| v1 | v2 |
|---|---|
| Tabs: Today, Diary, Health, Family | Today, Kitchen, Health, Family, as the brief names them. The diary lives inside Today ("Logged today") and Week |
| Titles at weight 650 and 700 | 600 maximum, as briefed |
| Ask first drawn in pen blue | Ask first uses the neutral `ask` colour so blue stays the action colour |
| Green tint for katoris under budget | Katoris use a quiet neutral tint until 80 %; green appears only with a verdict |
| A pen-blue calorie ring around the plate | Removed. Calories are not this product's number. The centre shows the one nutrient that matters most today |
| Capsule buttons | 12-point controls as briefed: sturdier and closer to a printed form than to a generic glass button |
| Hand-drawn stand-in icons | SF Symbols only, one rendering mode; the boards draw close stand-ins and name the exact symbol |
| Onboarding asked for documents before giving anything | A first real check happens on screen 4, before medicines or reports are asked for (section 13) |
| Permission prompts not designed | Every permission has its own moment and its own pre-screen (section 14) |
| No retention mechanic, or a streak by default | Rhythm: a weekly, forgiving, check-based habit with no points, flame or leaderboard, behind a flag (section 15) |

### 0.3 Deliberate changes to the master prompt (please confirm)

1. **Contrast fixes.** Four tokens failed WCAG AA in the brief's palette. Changed values are in section 3.2 with before and after ratios: `ink3` light #7C8380 → #666D6A, `ink3` dark #7E8682 → #8B938F, `go` text light #17804C → #16794A, and a new `onPen` token (dark mode labels on pen are #121413 because white on #8DA0FF is 2.44:1).
2. **Verdict glyph symbols.** White symbols fail 3:1 on the amber Have less fill, so the minus is drawn in ink and the glyph gets a 1.5-point edge in its text colour, the way amber road signs carry black symbols. In dark mode every symbol is #121413.
3. **Onboarding order.** One screen added (a first check, screen A4) and HealthKit moved from onboarding to the moment someone opens Readings or taps Connect Apple Health. Reason: FLOW's "give before you ask" and NOTIFY's "ask when they need it". All ten briefed screens remain.
4. **Dark pen.** #8DA0FF read as lavender on the warm-black ground; it is now #86A8FF (hue 223°), with better contrast.
5. **Plans placement.** FLOW says show the price right after the first win; the brief says never on clinical screens or during a check. Resolution: one plans screen at the end of first run, after the personalised budgets (a win that is not a verdict), with "Continue with Free" given equal weight. Never adjacent to a verdict.
6. **Streaks.** The brief bans streaks; the STREAK carousel and your note ask for one. Resolution: Rhythm (section 15). It passes the STREAK filter, counts checking rather than eating well, never appears on a clinical screen, and ships behind `FeatureFlags.rhythm` for half of new users.
8. **Founder's Pixlpin review (November 2026).** Katoris are always grey (no amber or red tints); the capture menu is a single column of labelled rows; confirm sheets use household-measure steppers with a live verdict and a plate-level answer; who set each target and when is shown in pen; the emergency call and the recording dot keep their system red.
7. **Check a meal button.** Implemented as the tab bar's bottom accessory on iOS 26 and later (a full-width labelled button above the tabs), with a floating labelled button as the iOS 17 to 25 fallback. Its label names the person being checked for ("Check a meal for Mummy" in caregiver mode).

---

## 1. Direction

**Product.** A food tracker that checks every meal against all of a person's chronic conditions and medicines, then gives one answer.

**Character.** Exact, calm, a little warm. A good family doctor who also cooks.

**World.** An Indian steel thali next to a printed lab report, corrected in ballpoint pen. Three materials, and nothing else:

| Material | Where it shows | How |
|---|---|---|
| Brushed steel | Ground colour, the plate, katoris, neutral fills | A cool grey-green neutral family (`ground`, `surface2`, `rule`), the plate's rim drawn as a tone shift inside one neutral |
| Printed paper | Lab values, recipe cards, the doctor's one-pager | White `surface`, hairline rules, tabular Anek figures, generous margins, sentence-case labels |
| Ballpoint pen | Actions, selection, the kitchen's edits, doctor's targets | One blue (`pen`), a struck line drawn like a real pen stroke, a handwritten-quality caption naming who the edit is for |

**Moments** (the only places with rich colour and detail): Today's plate, the verdict, and the recipe card with blue pen edits. Everything else is quiet grouped lists.

**Signature.** The four verdict shapes (circle, diamond, octagon, rounded square), used only where a verdict is given. One more device carries the product's name across every screen: the **ghost portion**, a ballpoint hatch inside a katori showing what a meal *would* add before it is logged.

**The one risk we take.** The home screen hero is a drawn steel thali instead of a ring chart or a stat tile. A 62-year-old in Ahmedabad recognises it before she reads a word, and no other health app could use it.

**Template check.** Swap the name for any other health app: the plate, the katori fills, the verdict shapes, the pen edits and the Hindi copy all stop making sense. That is the bar for every screen.

---

## 2. Principles

1. **One answer first, reasons on request.** Every check leads with shape, word and the condition that decided it. Breakdown, ranges and sources sit one tap below.
2. **The doctor's word wins, visibly.** Anything a clinician set is shown in pen with their name and the date. Defaults are labelled as defaults.
3. **Never guess.** When conditions truly disagree, the app says Ask first and adds the question to the next visit. When a portion is uncertain, it asks one question.
4. **Calm by default, serious when it matters.** Skip today, Ask first and urgent help switch to serious mode: no guide mark, no celebration, plain words, the next step in reach.
5. **Built for the oldest person in the room.** Kamla, 62, large text, Hindi first. Every screen is designed at AX3 in Hindi before it is called finished.
6. **Native first, custom where the product needs it.** NavigationStack, TabView, sheets with detents, grouped lists, system materials. Custom drawing only for the plate, the verdict, the recipe card and the range band.
7. **Earn every notification.** Medicines and caregiver alerts own the channel. Nothing else interrupts unless the person asked for it.

---

## 3. Colour ("Steel plate")

### 3.1 Tokens

Defined in `DesignSystem/Resources/Colors.xcassets` with Any and Dark appearances and a High Contrast variant for each; exposed as `Color.vn.<token>`. No literal colours in view code.

| Token | Light | Dark | Use |
|---|---|---|---|
| `ground` | #ECEEEB | #121413 | App background (the steel) |
| `surface` | #FFFFFF | #1C1F1E | Grouped lists, cards, sheets' content |
| `surface2` | #F4F5F3 | #252928 | Insets, wells, katori bowls, swap cards |
| `ink` | #17191A | #F2F3F1 | Primary text, glyph symbols in dark mode |
| `ink2` | #555C59 | #A7AEAA | Secondary text |
| `ink3` | **#666D6A** | **#8B938F** | Tertiary text, placeholders, disabled labels |
| `rule` | #DCE0DD | #2E3331 | Hairlines and separators (decorative) |
| `pen` | #2539A6 | #86A8FF | The one accent: primary actions, selection, links, kitchen edits, clinician targets |
| `penDeep` | #18246F | #C9D6FF | Pressed state for pen, the deep band behind the Welcome plate |
| `onPen` | #FFFFFF | **#121413** | Labels and symbols on a pen fill |
| `penWash` | pen at 10 % | pen at 18 % | Selected row fill, focus ring halo, secondary button fill |
| `go` | **#16794A** | #5FD39A | Go ahead text |
| `goFill` | #1E9A5C | #2FA46B | Go ahead glyph fill |
| `less` | #8F5300 | #F5B94F | Have less text, glyph edge |
| `lessFill` | #E19A0C | #C9860A | Have less glyph fill |
| `skip` | #B3261E | #FF8A80 | Skip today text, glyph edge |
| `skipFill` | #DC3B2E | #D9483D | Skip today glyph fill |
| `ask` | #555C59 | #A7AEAA | Ask first text and glyph fill |
| `broth` | ink at 12 % | ink at 14 % | Katori fill when not near or over |
| `brothNear` | ink at 20 % | ink at 22 % | Katori fill in the near state (what is left won't cover the meals still ahead) |
| `brothOver` | ink at 30 % | ink at 32 % | Katori fill above 100 % |
| `sos` | #D70015 | #D70015 | The emergency call button on urgent help, and nothing else (Apple's increased-contrast system red; white text 5.38:1) |

Rules:
- Neutrals carry the app. Count the pen on a screen: one primary button, selection, links, and edits. If more than that is blue, something is wrong.
- Verdict colours appear only with a verdict, and always with their shape and word. Katoris are always steel grey: near and over are shown by a darker grey, an ink meniscus or rim and a text cue ("Near today's limit"), never by amber or red. This overrides the master prompt's 80 % amber and 100 % red tints (founder decision, after the Pixlpin review), so green, amber and red only ever mean a verdict. Verified sources are marked with a grey `checkmark.seal` or a text tag, never a green check.
- Two system conventions keep their red, small and far from any verdict: the recording dot (5 pt, system red) and the emergency call button on urgent help (`sos`).
- Nothing else gets colour: no category colours, no coloured icons, no coloured section headers, no purple anywhere.
- Dark mode is designed, not inverted: the ground is a warm-black steel, cards lift by lightness (not shadow), pen lightens to stay legible, fills deepen so glyphs keep their weight.

### 3.2 Contrast record (WCAG 2.2, computed)

Text needs 4.5:1. Graphics needed to understand a state need 3:1.

Light mode, text on background:

| Text | on ground | on surface | on surface2 |
|---|---|---|---|
| ink | 15.12 | 17.64 | 16.13 |
| ink2 | 5.88 | 6.86 | 6.27 |
| ink3 (was #7C8380: 3.32 / 3.88 / 3.55, failed) | 4.54 | 5.30 | 4.85 |
| pen | 8.13 | 9.48 | 8.67 |
| go (was #17804C: 4.26 on ground, failed) | 4.65 | 5.43 | 4.96 |
| less | 5.28 | 6.17 | 5.64 |
| skip | 5.60 | 6.54 | 5.98 |
| ask | 5.88 | 6.86 | 6.27 |
| onPen (#FFFFFF) on pen | 9.48 | | |

Dark mode, text on background:

| Text | on ground | on surface | on surface2 |
|---|---|---|---|
| ink | 16.62 | 14.92 | 13.23 |
| ink2 | 8.17 | 7.34 | 6.50 |
| ink3 (was #7E8682: 4.45 on surface, 3.94 on surface2, failed) | 5.87 | 5.27 | 4.67 |
| pen (#86A8FF; was #8DA0FF, moved from hue 230° to 223° so it reads blue, not lavender) | 7.98 | 7.17 | 6.35 |
| go | 9.93 | 8.92 | 7.90 |
| less | 10.51 | 9.44 | 8.37 |
| skip | 8.10 | 7.28 | 6.45 |
| ask | 8.17 | 7.34 | 6.50 |
| onPen (#121413) on pen (white was 2.44, failed) | 7.98 | | |

Verdict glyphs (symbol on fill, fill against its background):

| Glyph | Light symbol | Ratio | Fill vs surface | Dark symbol | Ratio | Fill vs surface |
|---|---|---|---|---|---|---|
| Go ahead | white | 3.60 | 3.60 | #121413 | 5.85 | 5.26 |
| Have less | ink #17191A | 7.42 | 2.38, so a 1.5 pt `less` edge (6.17) defines the shape | #121413 | 6.08 | 5.46 |
| Skip today | white | 4.46 | 4.46 | #121413 | 4.36 | 3.91 |
| Ask first | white | 6.86 | 6.86 | #121413 | 8.17 | 7.34 |

Every glyph is also drawn with a 1.5 pt edge in its text colour, so the silhouette reads at 3:1 or better in both modes and under Smart Invert.

### 3.3 Increase Contrast and Reduce Transparency

- Increase Contrast: `ink2` becomes `ink` at 82 %, `rule` doubles in darkness (#B9BFBB light, #4A514E dark), katori rims go from 1.5 to 2 pt, the range band's target zone gains a 1 pt outline, glyph edges go to 2 pt.
- Reduce Transparency: the tab bar, the Check a meal accessory and the sheet backdrops use opaque `surface` with a top hairline; no blur.
- Smart Invert: the plate, glyphs and recipe card set `accessibilityIgnoresInvertColors(true)` so their meaning survives.

---

## 4. Type

### 4.1 Families

| Role | Latin | Devanagari | Why |
|---|---|---|---|
| Titles, numbers, the verdict word | Anek Latin | Anek Devanagari | One family designed in India with true Devanagari partners. Slightly condensed widths fit long Hindi titles; `tnum` gives tabular figures |
| Body, lists, buttons | Martel Sans | Martel Sans (Devanagari) | A humanist sans with calligraphic stress and open letters, in both scripts from one hand (Dan Reynolds). It reads like a letter from a person, where Hind read like a form. Slightly wider than Hind, so wrapping is checked on every screen |
| Handwritten moments only | Kalam | Kalam (Devanagari) | Indian Type Foundry's handwriting face. Used only where a person's hand is the meaning: the kitchen's pen edits on recipes ("for kidney health") and a limit the doctor wrote ("Under 2,000 mg a day", the corrected 2,000 mg on budgets). Never for anything the person must act on, never below 16 pt, always in `pen` |

Files (OFL 1.1, bundled with their licences in `DesignSystem/Resources/Fonts/` and registered under `UIAppFonts`):
- `AnekLatin[wdth,wght].ttf` (variable; set width 90 and weights 400, 500, 600 via font variation attributes) or the static instances `AnekLatin_SemiCondensed-Regular/Medium/SemiBold.ttf` if the variable route adds launch cost. Verified: the font carries `tnum`, `case`, `zero`, the ₹ sign and a true minus; default digits are proportional, so `.monospacedDigit()` is required on every changing number.
- `AnekDevanagari-Regular/Medium/SemiBold.ttf`.
- `MartelSans-Regular/SemiBold/Bold/ExtraBold.ttf`. Martel has no medium, so text roles map one step up: regular stays Regular, medium uses SemiBold, semibold uses Bold. At the same size its SemiBold weighs what Hind's Medium did, so the hierarchy is unchanged.
- `Kalam-Regular.ttf`.
- All of them, with their licences, are in `design/fonts/`.

### 4.2 Scale

Every style maps to a `Font.TextStyle` with `relativeTo:` so it scales to AX5. No fixed sizes in views. Weights: Regular and SemiBold for text (Bold only for `headline`), Anek 600 for titles and 650 for the stamped figure. Nothing heavier. Sentence case everywhere; no all-caps, no letter-spaced labels, no italics for emphasis.

| Token | Default size / leading | Family, weight | relativeTo | Tracking | Use |
|---|---|---|---|---|---|
| `figure` | 52 / 52 | Anek 600, tnum | .largeTitle | −0.6 | The plate's centre number, a lab value hero |
| `largeTitle` | 34 / 38 | Anek 600 | .largeTitle | −0.4 | Screen titles, the verdict word |
| `title` | 28 / 32 | Anek 600 | .title | −0.3 | Recipe name, first-run headings |
| `title2` | 22 / 27 | Anek 600 | .title2 | −0.2 | Card titles, dish names |
| `headline` | 17 / 23 | Martel Sans Bold | .headline | 0 | Row titles that matter, "Decided by" |
| `body` | 17 / 25 | Martel Sans Regular | .body | 0 | Default text |
| `bodyEmph` | 17 / 25 | Martel Sans SemiBold | .body | 0 | Pen edits, emphasis without italics |
| `callout` | 16 / 23 | Martel Sans Regular | .callout | 0 | Reasons, helper text in cards |
| `subheadline` | 15 / 21 | Martel Sans Regular | .subheadline | 0 | Secondary row text, dates |
| `footnote` | 13 / 18 | Martel Sans Regular | .footnote | 0 | Sources |
| `caption` | 12 / 16 | Martel Sans SemiBold | .caption | +0.1 | The floor. Katori labels, chart axes |
| `hand` | 16 / 20 and up | Kalam Regular, `pen` | .callout | 0 | Edit captions on recipes ("for kidney health"), a limit the doctor wrote. Nothing else |
| `number` | inherits size | Anek 500, tnum | inherits | 0 | Every value with a unit |
| `figure` | 40 to 52 | Anek 650, width 75 %, tnum | .largeTitle ×1.2 | −0.2 | The stamped figure: hero numbers only (plate centre, room left for the next meal, nutrient detail, a lab result). Unit beside it in Martel Sans SemiBold, 15, `ink2` |

Hindi: Anek Devanagari and Martel Sans at the same point sizes, line height ×1.2 (body 17 / 30). Test every screen in Hindi at AX3 and fix clipping; `Text` never gets `lineLimit(1)` on Hindi strings without a `minimumScaleFactor` floor of 0.9 and a tested fallback layout.

Numbers: one format everywhere. Thousands use Indian grouping in both languages (1,200; 12,000; 1,20,000). Units follow the number with a space (520 mg, 7.4 %, 5.2 mmol/L). Ranges use "to" in prose ("1 to 1½ katori") and an en dash only in tables (3.5–5.0). Fractions of household measures use ½, ¼, ¾. Latin digits in both languages; Devanagari digits are a later setting if research asks for it.

### 4.3 SwiftUI

```swift
// DesignSystem/Typography/VNFont.swift
public enum VNFont {
    public static func anek(_ size: CGFloat, _ weight: Font.Weight, relativeTo style: Font.TextStyle) -> Font {
        .custom("AnekLatin-SemiCondensed\(weight.suffix)", size: size, relativeTo: style)
    }
    public static let largeTitle = anek(34, .semibold, relativeTo: .largeTitle)
    public static let title      = anek(28, .semibold, relativeTo: .title)
    public static let title2     = anek(22, .semibold, relativeTo: .title2)
    public static let figure     = anek(52, .semibold, relativeTo: .largeTitle)
    public static let headline   = Font.custom("MartelSans-Bold",     size: 17, relativeTo: .headline)
    public static let body       = Font.custom("MartelSans-Regular",  size: 17, relativeTo: .body)
    public static let bodyEmph   = Font.custom("MartelSans-SemiBold", size: 17, relativeTo: .body)
    public static let hand       = Font.custom("Kalam-Regular",       size: 17, relativeTo: .callout)
    // ...callout, subheadline, footnote, caption likewise
}

// Every changing number:
Text(value, format: .number).font(VNFont.title2).monospacedDigit()
```

The Devanagari cascade is set once with `UIFontDescriptor` cascade lists so a mixed English and Hindi string picks Anek Devanagari or Martel Sans for Devanagari runs without per-view work.

---

## 5. Layout, spacing and shape

### 5.1 Grid and spacing

4-point grid. Spacing tokens: `xxs 4`, `xs 8`, `s 12`, `m 16`, `l 20`, `xl 24`, `xxl 32`, `xxxl 40`.

- Screen margins 16 (20 on Pro Max and Plus widths, readable width capped at 600 on iPad and iPhone Duo's inner display, centred).
- Between cards 12. Between a section header and its group 8. Between sections 24.
- Grouped-list rows at least 52 tall; text-only rows at least 44.

### 5.2 Shape

| Element | Radius |
|---|---|
| Controls: buttons, text fields, segmented controls, steppers | 12 |
| Cards (plate card, swap well, recipe card) | 20 |
| Tags and chips | capsule |
| Photos and dish thumbnails | 12 (inside a 20 card with 8 padding: 12 = 20 − 8) |
| Sheets, alerts, tab bar | system |

Nested radius is always outer minus padding.

### 5.3 Targets

- Every target at least 44 × 44.
- The main actions on Today and the verdict screen at least 56 tall: Check a meal, Check my lunch, Log it, See safer options.
- Never two targets closer than 8 apart. Swipe actions always duplicated in a context menu and an Edit mode.

### 5.4 Structure

- `TabView` with four tabs: **Today** (`circle.circle`), **Kitchen** (`frying.pan`), **Health** (`heart.text.square`), **Family** (`person.2`). Labels always visible.
- **Check a meal** is persistent on the four tab roots, and tapping it opens the capture surface in place (section 9.4), not a sheet: on iOS 26 and later it is the tab bar's bottom accessory (`tabViewBottomAccessory`), a full-width pen button with the label and `viewfinder` symbol; it collapses into the bar on scroll (`tabBarMinimizeBehavior(.onScrollDown)`) and still reads "Check". On iOS 17 to 25 it is a 56-point labelled button floating above the standard tab bar via `safeAreaInset(edge: .bottom)`.
- **Its label follows the day.** Around a usual meal time it names that meal ("Check my lunch", "Check dinner"); otherwise "Check a meal". In caregiver mode it names the person ("Check Mummy's lunch"). Because the accessory is the screen's one primary action, cards on tab roots never carry their own pen button (the next-meal card shows the room left for that meal instead).
- **Detail screens hide the tab bar** (`.toolbar(.hidden, for: .tabBar)`) and show their own bottom action bar: the verdict, the recipe card, cooking mode, lab review. One primary action per screen, always.
- Each tab owns a `NavigationStack` with large titles. Titles name the context ("Today", "Thursday", "Rajma masala"), never a greeting.
- Sheets with detents for the log flow (medium for the log sheet, large for the verdict); full-screen covers only for the camera, cooking mode and urgent help.
- Native `List(.insetGrouped)` and `Form` wherever a list fits. Custom views only for the plate, the verdict block, the recipe card, the range band and Rhythm.
- The person switcher (caregivers and family plans) is a toolbar avatar on Today and Family, opening a menu of people. The active person's name appears in the Check a meal label.

---

## 6. Iconography

SF Symbols only, monochrome rendering, coloured with text colours (`ink`, `ink2`, `pen` for actionable). Regular weight beside body text, medium beside semibold. No emoji. No sparkles, wands or stars for anything model-driven. No filled circles, diamonds, octagons or rounded squares in verdict colours anywhere except verdict glyphs.

| Use | Symbol |
|---|---|
| Today tab | `circle.circle` |
| Kitchen tab | `frying.pan` |
| Health tab | `heart.text.square` |
| Family tab | `person.2` |
| Check a meal | `viewfinder` |
| Take a photo | `camera` |
| Say it | `mic` |
| Scan a packet | `barcode.viewfinder` |
| Restaurant menu | `menucard` |
| From my recipes | `book.closed` |
| Ask a question | `questionmark.bubble` |
| Search dishes | `magnifyingglass` |
| Read aloud | `speaker.wave.2` |
| Ask a doctor | `stethoscope` |
| Swap | `arrow.left.arrow.right` |
| Medicines | `pills` |
| Lab results | `testtube.2` |
| Conditions | `list.bullet.clipboard` |
| Doctor visit, PDF | `doc.text` |
| Readings | `waveform.path.ecg` |
| Scan a document | `doc.viewfinder` |
| Alerts | `bell` |
| Quiet hours | `moon` |
| Timer | `timer` |
| Week plan | `calendar` |
| Shopping list | `basket` |
| Share | `square.and.arrow.up` |
| Language | `character.bubble` |
| Text size | `textformat.size` |
| App lock | `faceid` |
| Privacy and data | `lock.shield` |
| About the evidence | `books.vertical` |
| Urgent call | `phone` |
| Offline | `wifi.slash` |
| Something went wrong | `exclamationmark.triangle` |
| Disclosure | system chevron |

The design boards draw close stand-ins in SVG (1.5 pt stroke beside regular text, 2 pt beside semibold); production uses the named symbol.

### 6.1 Logo and app icon

The symbol is **व**, the first letter of वीणा, drawn as a katori hanging from the headline (the shirorekha) and filled to its level. The white counter is the room left. The founder chose it in November 2026 from three concepts; the reasoning and tests are in `design/logo/concepts.md`.

- **Files:** `design/logo/kit/`. It contains:
  - `svg/`: 40 masters, 8 artworks × 5 colour variants;
  - `png/`;
  - `app-icon/`: the Xcode `AppIcon.appiconset` with light, dark and tinted icons, plus Icon Composer layers;
  - `web/`;
  - `guide/usage-guide.pdf`;
  - `board/`.
- **Geometry:** `design/logo/tools/mark.py`, on a 256 grid. u = 24, the headline's thickness, is the spacing unit; clear space is 2u. There are three drawings:
  - main, for 24 px and up;
  - reversed, 1 unit thinner, for light on dark;
  - small, a pixel-snapped cut for 16–23 px.
- **Colour:**
  - on light: the symbol in pen and the name in ink;
  - on dark: the symbol in pen dark and the name in white;
  - one-colour versions: pen, black or white;
  - app icon: white on pen deep;
  - verdict colours and the four verdict shapes never appear in the logo.
- **Horizontal lockup:** the name hangs from the same line as the symbol. Its cap height runs from the headline's top to the katori's fill level.
- **Bilingual lockups:** Anek Latin's cap height equals Anek Devanagari's headline height (0.639 em), so "VeenaAI" and "वीणा" are set at one height.
- **In the app:** the Welcome band uses the white bilingual horizontal lockup at 32 pt, because it is the first screen Hindi-first users see. The app icon appears in widgets, notifications and the Live Activity. In the boards, `gen.py appicon` and `gen.py logo` draw both from the kit.
- **Hand-off for the Swift build:**
  1. Drop `AppIcon.appiconset` into `Assets.xcassets`.
  2. On a Mac, build the iOS 26 Liquid Glass icon in Icon Composer from `icon-composer/background.svg` and `mark.svg`.
  3. Check it in the clear and tinted appearances.

---

### 6.2 Dish sketches

A food app that never shows food feels like a spreadsheet. Wherever a list row stands for something eaten, it carries a small sketch of the dish, drawn top-down like the plate and in the ballpoint world: graphite lines (`ink2`), the food's outline at 1.3 pt over a `surface` fill, details at 0.9 pt, on a 40 pt `surface2` tile (radius 11). Kamla recognises idli and sambar faster than she reads "2 idli, sambar, chai".

- **Kinds (one per dish archetype):** idli with sambar; a katori of chana or other pulses (dots); rajma chawal (a rice mound beside a katori of beans); dal with rice; dal with roti; coconut water; a packet for anything scanned from a barcode or label. The engine maps each logged dish to its archetype. When it is unsure it shows the dal-with-rice sketch's katori alone, never a wrong dish.
- **Where:** Logged today, Recent verdicts and Last check (Family and caregiver), Safer swaps, and "What used it" on a nutrient. The sketch is identification, not decoration. Verdict headers keep the photo the person took (or nothing).
- **Never:** in serious mode headers (Skip today, Ask first, urgent help), and never coloured. Family and caregivers see the sketch, never the person's photo: photos stay on the iPhone.
- **Drawing rules:** no faces. A curve inside a round shape reads as a smile at 40 pt, so highlights sit near the rim and liquids are shown with specks, not arcs.

## 7. Signature components

### 7.1 Verdict glyphs

Four `Shape`s in `DesignSystem/Verdict/`. Each is a fill plus a 1.5 pt edge in the verdict's text colour plus a symbol, sized by `@ScaledMetric(relativeTo: .largeTitle)` so they grow with Dynamic Type.

| Verdict | Shape | Symbol | Haptic on reveal | VoiceOver |
|---|---|---|---|---|
| Go ahead | Circle | Check (stroke 0.11 × size, round caps) | `.success` | "Go ahead." |
| Have less | Diamond: a square rotated 45°, corner radius 0.12 × size | Minus | `.warning` | "Have less." |
| Skip today | Regular octagon, corner radius 0.06 × size | Cross | `.error` | "Skip today." |
| Ask first | Rounded square, corner radius 0.24 × size | Question mark (SF `questionmark`, medium) | none | "Ask first." |

Sizes: 16 (rows), 24 (breakdown, search), 40 (cards), 64 (verdict screen). Optical sizing: the diamond is drawn at 1.08× so it reads the same visual size as the circle; the octagon at 1.02×.

The glyph never appears alone. It is always followed by the word, and on the verdict screen by "Decided by <condition>". The combined accessibility element reads, for example: "Have less. Decided by kidney health. Rajma is high in potassium."

```swift
public struct Octagon: Shape {
    public func path(in rect: CGRect) -> Path {
        let s = min(rect.width, rect.height), c = s * (1 - 1 / sqrt(2)) / 2 // corner cut
        var p = Path()
        p.move(to: CGPoint(x: rect.minX + c, y: rect.minY))
        p.addLine(to: CGPoint(x: rect.maxX - c, y: rect.minY))
        p.addLine(to: CGPoint(x: rect.maxX, y: rect.minY + c))
        p.addLine(to: CGPoint(x: rect.maxX, y: rect.maxY - c))
        p.addLine(to: CGPoint(x: rect.maxX - c, y: rect.maxY))
        p.addLine(to: CGPoint(x: rect.minX + c, y: rect.maxY))
        p.addLine(to: CGPoint(x: rect.minX, y: rect.maxY - c))
        p.addLine(to: CGPoint(x: rect.minX, y: rect.minY + c))
        p.closeSubpath()
        return p
    }
}

public struct VerdictGlyph: View {
    let kind: VerdictKind
    @ScaledMetric(relativeTo: .largeTitle) private var size: CGFloat = 64
    public var body: some View {
        kind.shape
            .fill(kind.fill)
            .overlay(kind.shape.stroke(kind.edge, lineWidth: 1.5))
            .overlay(kind.symbol.foregroundStyle(kind.onFill))
            .frame(width: size, height: size)
            .accessibilityHidden(true) // the row or card owns the spoken verdict
    }
}
```

### 7.2 Today's plate

A steel thali seen from above, drawn in one `Canvas` pass with `drawingGroup()`. No photos, no shadows outside the plate.

Geometry (R = plate radius; plate diameter = min(available width − 32, 320)):
- **Rim:** circle R, `surface2` fill, 1 pt `rule` edge. A highlight arc from 200° to 290° (light from the upper left) drawn as a tone shift from `surface2` to `surface` inside the rim band (0.93R to R). The only gradient in the app, and it stays inside one neutral.
- **Bed:** circle 0.90R, `surface` fill, a 1 pt inner hairline at 0.90R in `rule`.
- **Katoris:** up to five, spaced evenly around the plate starting at the top, the way katoris line the edge of a real thali: centres on a circle of 0.62R (0.56R for three or fewer), each of radius 0.24R (0.27R for three or fewer). Plate diameter 340 on a 390-point screen.
- **Lathe ring:** one faint concentric circle at 0.37R in `rule`, like the spun lines on steel; it frames the centre.
- **Centre:** the stamped figure (46, see `figure`), its unit and a caption that shows the sum ("1,440", "mg potassium", "left of 2,000 today"), centred as a block inside the clear area between the katoris. The katoris show what was eaten; the centre shows what is left of the deciding nutrient, and the caption makes the arithmetic visible. On an empty day the caption is just "left today".
- **Spun lines:** two faint concentric hairlines at 0.80R and 0.845R (`rule`, 0.5 pt, 55 %), like lathe-turned steel.
- **The light of the hour:** the thali catches the kitchen's light. A short glint (2.6 pt, 68° of arc) sits on the rim where the light falls, sweeping from the upper left at 7 am to the right by 7 pm. From 4 pm, evening tea, the glint warms and a soft warm reflection lies on the lit side of the bed. It is the only warm tone in the app, kept inside the steel, never on a katori, and plates under 200 pt omit it. It changes with the clock, not the theme: dark mode keeps it as a faint glint.
- **Beaten rim:** a 1 pt white line at 0.962R, like the hammered edge of a steel thali; the bed takes a soft sheen from `surface` at its centre to `surface2` at the edge. Dark mode lowers both to a glint.

Each katori:
- Rim: circle, `surface` fill, 1.5 pt edge in `rule`, a thin highlight on its upper left.
- Bowl: circle at rim − 3 pt, `surface2` fill.
- Fill: a rectangle clipped to the bowl, rising from the bottom to the share of today's budget used, capped visually at 100 % (over budget shows as a full bowl plus the over state).
- Surface: in the normal state the fill's own edge marks the level, with no line (a line at label height read as a strike-through). Near and over add the 2.5 pt `ink` line.
- Label: nutrient name (caption, `ink2`, haloed in the bowl colour so the surface never cuts it; `ink` when the fill covers it) above the centre; amount used (Anek 600, 15, `ink`) on a steel tag below it, a pill in `plateHi` with a 0.75 pt `plateEdge` edge, so it reads at any fill level.
- The deciding nutrient's name is set in `ink` 600, so the katori the centre figure talks about is the one that stands out.
- Physicality: a soft contact shadow under each katori (ink at 7 %, 1.6 pt down), a white highlight arc on the upper-left of its lip, and a white inner lip line on the plate rim. Dark mode lowers each to a faint glint.

**Near is judged against the meals still to come.** A katori turns near when what is left today is less than the allowances of the usual meals still ahead (so 85 % at 1 PM is near, while 90 % at 9:30 PM after dinner is simply a day that landed on target). After the last usual meal, only the over state shows. The engine owns this calculation; the plate only draws it.

| State | Fill | Meniscus | Rim | Text cue (under the plate) |
|---|---|---|---|---|
| Not near (enough left for the meals ahead) | `broth` | none (the fill edge) | `rule` | none |
| Near (less left than the meals ahead need) | `brothNear` (darker grey) | `ink`, 2.5 pt | `rule` | "Potassium is near today's limit." |
| Over 100 % | `brothOver` (darkest grey) | `ink`, 2.5 pt | `ink` 2.5 pt | "Potassium is over today's limit." |
| No budget yet | empty bowl | none | `rule` dashed | "Add a lab report to set this." |

The centre number is chosen by the engine: the nutrient with the least room left relative to its budget, weighted toward the most fragile organ (kidney before heart before metabolic). It shows what is **left**, because Kamla's question is "what can I still eat?".

Accessibility: the plate is one container whose children are the katoris, read as a list: "Potassium. 1,620 of 2,000 milligrams used. 380 left. Near today's limit. Button." Each katori is a button (opens nutrient detail). At accessibility sizes the plate shrinks to 220 points and a full list of nutrients appears below it with the same information in text.

Performance: the plate redraws only when the day's totals change; katori fill animates one property (a 0 to 1 level) through `animatableData`.

### 7.3 Ghost portion

On the verdict screen and in swaps, a row of mini katoris (one per tracked nutrient) shows today's fill plus what this meal would add, drawn as a **ballpoint hatch**: 45° lines, 1.25 pt, 5 pt apart, clipped to the band between the current level and the projected level, topped by a dashed line. The hatch is always grey: `ink2` for nutrients within 80 % of the meal allowance, and a heavier `ink` hatch (1.6 pt) for the nutrient that decides the verdict, so it stands out without any colour or legend. That nutrient also leads the row and its name and added amount are set in `ink` 600: order and weight say which number decides before the eye reads the labels. On a Go ahead verdict nothing decides, so the row keeps its standard order. If the projection passes 100 %, the hatch continues to the rim and the rim takes the over state. When the person taps Log it, the hatch turns into solid fill with one `.smooth` spring (section 9.4). This makes "what will this do to my day" visible before eating, which no text can do as fast.

### 7.4 Recipe card

A printed recipe with the kitchen's edits written over it in ballpoint blue.

- Card: `surface`, radius 20, 20 padding, a hairline under the title block. Title in `title`, then a line of plain facts ("North Indian, serves 4, 50 minutes") in `subheadline` `ink2`.
- Ingredient rows: quantity column (Anek 500, tnum, right-aligned to a 72-point column) then the ingredient in `body`.
- **Edited row:** the original line stays in place in `ink2` with a struck line drawn over it in `pen` (1.5 pt, a gentle irregular path that rises about 1 pt across its length, not a typographic strikethrough). Beneath it the adapted line in `pen`, `bodyEmph`. Beneath that a caption in `pen`, `footnote`: "for kidney health". A 2 pt pen tick in the left margin marks every edited row so a scan down the card shows how much changed.
- **Added row** (a side, a method step): pen text with a small `+` in the margin, no strike.
- **Removed row:** struck in pen, caption "removed for blood pressure", no replacement line.
- **Condition toggles:** a row of capsule toggles above the ingredients ("Kidney health", "Diabetes", "Blood pressure"). Switching one off cross-fades its edits away (strike undraws, the pen line fades, the original returns to `ink`) over 0.25 s; switching it on draws them back. A footnote below explains: "Switching a condition off shows the original recipe. Your own verdict always uses all your conditions."
- Footer: nutrients per serving against today's budget, then the sign-off: "Adapted by the VeenaAI kitchen. Reviewed by <dietitian>, <date>." Until review, it reads "Dietitian review pending" and the recipe is excluded from release builds.

### 7.5 Range band

For lab values. A 12 pt tall track in `surface2` with radius 6; the person's target zone as a `rule`-outlined band filled with `broth`; the reading as an 18 pt `ink` marker (a vertical 3 pt bar with a 7 pt dot on top), the value printed above the marker. Values outside the track clamp to the ends with a small arrow. Endpoints labelled under the track in `caption`. If the doctor set the range, the zone outline is `pen` and a footnote names them. The person's own reading carries a pen annotation, "you, 9 November", with a short hand-drawn arrow to the marker (a stroke like a ballpoint, not a handwriting font). Where a doctor's target replaces a standard value, the standard value stays visible, struck through in pen, with the doctor's value beside it in pen, exactly like the recipe card's edits. VoiceOver: "Potassium 5.2 millimoles per litre, on 9 November. Your range is 3.5 to 5.0. Above range."

### 7.6 Veena, the guide

A stylised mark only: a katori seen from the side with two short steam strokes, drawn with the same 1.5 pt stroke as the icons, in `ink2`. It marks Veena's explanations (Ask a question, "Why this answer") and the voice in Ask Veena. Read-aloud buttons use the plain speaker symbol, because a speaker is the clearer affordance for an older reader. Never a face, never a cartoon person, never an avatar with a name tag. It is removed completely on Skip today, Ask first, urgent help and any error that blocks a check, so nobody mistakes reassurance for authority.

### 7.7 Rhythm row

Seven small katoris seen from the side (a shallow bowl: a half ellipse with a 1.5 pt rim line), one per weekday. Counted days are filled `ink2`; days not yet reached are outlined `rule`; paused days carry a lid (a short line above the rim) and read "paused". No colour, no flame, no number above seven. See section 15.

---

## 8. Component library

Every component lives in the `DesignSystem` package with a preview for light, dark, AX5, Hindi and Increase Contrast in the gallery app.

### 8.1 Buttons

| Style | Look | Height | Use |
|---|---|---|---|
| `primary` | `pen` fill, `onPen` label (Hind 600, 17), radius 12 | 56 on Today and the verdict, 50 elsewhere | One per screen: the next step |
| `secondary` | `penWash` fill, `pen` label | same as primary | The alternative next step ("See safer options") |
| `plain` | `pen` label, no fill | 44 | Tertiary actions, "Not now" |
| `serious` | `ink` fill, `surface` label | 56 | Urgent help calls only |
| `destructive` | `skip` label, no fill, inside a confirmation dialog | 44 | Delete data, remove a person |
| `toolbar` | SF Symbol plus label in `pen`; icon-only only when the system does it (close, share) and always with an accessibility label | 44 | Read aloud, Share |

Press: scale 0.97 and `penDeep` fill, `.snappy(duration: 0.18)`, on touch-down; release reverses from the current value. Disabled: `surface2` fill, `ink3` label, never invisible. Loading: label stays, a small progress view replaces the leading symbol; the button never changes width.

Button labels are verbs first: "Check my lunch", "Log it", "Use this swap", "Ask Dr Mehta", "Confirm 4 values".

### 8.1b Who set it, and when

Every clinician target, budget change and medicine carries a provenance line in `pen`, `footnote`: who set it, when, and who entered it ("Set by Dr Mehta on 12 October. Entered by Priya on 13 October."; "Updated 23 November by Priya."). In a family app, knowing who changed what is part of trust. The same line appears in the verdict breakdown next to the target it used.

### 8.2 Rows and lists

- **Standard row:** 52 min height, 16 horizontal padding, optional 32-point leading symbol tile (`surface2`, radius 8, symbol in `ink`), title in `body`, secondary line in `subheadline` `ink2`, trailing value or chevron.
- **Meal row:** time and meal name ("Lunch, 1:05 PM"), items in `subheadline`, trailing 16-point verdict glyph plus the verdict word in `footnote` in its text colour.
- **Medicine row:** generic name with brand in `ink2` ("Telmisartan, Telma 40 mg"), schedule, trailing `Mark taken` button (44 high, bordered). Taken state shows a check and the time.
- **Lab row:** analyte, value with unit (tnum), date. A mini range band (60 × 8) and a status word appear only for values that drive a budget or carry a clinician target, so a kidney patient is not shown four alarming "out of range" bands with nothing to act on.
- Section headers: `subheadline` 600 `ink2`, sentence case, 8 above the group. Footers: `footnote` `ink2`.

### 8.3 Chips and toggles

- **Tag chip:** capsule, 32 high, `surface2` fill, `subheadline` 500 `ink`. Used for conditions, cuisines, "Your usual" dishes.
- **Toggle chip:** capsule, selected = `penWash` fill, `pen` label, a leading checkmark; unselected = `surface` fill with a `rule` edge. Selection never relies on colour alone: the check carries it.
- **Segmented control:** system `Picker(.segmented)`, used for language, nutrient picker on Week, portion sizes.
- **Toggle:** system `Toggle`, tinted `pen`, not green (green means Go ahead here).
- **Household-measure stepper:** a 56-point control (− value unit +) that moves in half steps, with the measure chosen from capsule chips above it (katori, roti, glass, spoon, piece). No keypad: typing "0.5" is hard for older users. At AX5 the stepper grows to 104 points and the measure chips stack as a list.

### 8.4 Cards and wells

- **Card:** `surface`, radius 20, padding 16. Used only for the plate, the next meal, the recipe card, Rhythm and a few hero blocks. Everything else is a grouped list.
- **Well:** `surface2`, radius 12, padding 12, inside a card. Used for swaps, confidence notes, the doctor's targets.
- **Banner:** inside the content, not floating. `surface2` fill, leading symbol, one line of what happened and one action. Offline, sample data, plan limits.

### 8.5 Sheets, dialogs and toasts

- Sheets: system sheets with grabber, `presentationDetents([.medium, .large])` for the log sheet, `.large` for the verdict, `presentationBackgroundInteraction` off for clinical sheets.
- Confirmation dialogs for destructive and irreversible actions only (delete all data, remove a caregiver, log a Skip today meal as eaten is not destructive and gets no dialog).
- Toast after logging: a small capsule at the top of Today, `surface` with a hairline, "Lunch logged. Undo", 4 seconds, swipe up to dismiss, paused while VoiceOver is focused on it. Announced with `AccessibilityNotification.Announcement`.

### 8.6 Empty, loading, offline and error states

| State | Design |
|---|---|
| Empty | The real container, drawn empty (an empty plate, an empty list frame), one sentence that says what will appear here, one button that makes it appear. Never an illustration |
| Loading under 300 ms | Nothing; keep the old content |
| Loading over 300 ms | Skeleton rows with the final layout's geometry in `surface2`; no shimmer, no spinner in the middle of the screen |
| Offline | Banner: "You're offline. Checking, logging and recipes all work here. Family updates will send when you're back online." |
| Error | What happened, then what to do: "We couldn't read this page. Try again in brighter light, or type the values." with "Try again" and "Type them" |

### 8.7 Charts

Swift Charts, `ink2` marks, budget as a dashed `ink3` line with its value labelled (a `rule`-coloured line disappears on white), a day over budget drawn with a 2 pt `skip` outline plus the word "Over" (never colour alone), lab results as `pen` point marks with labels on the same timeline. Every chart has an `accessibilityChartDescriptor` (audio graph) and a one-line text summary above it ("Potassium stayed under budget on 5 of 7 days").

---

## 9. Motion

Smooth, physical, never in the way. Motion explains where something came from and what changed; it never decorates.

### 9.1 Tokens

```swift
public enum VNMotion {
    public static let press    = Animation.snappy(duration: 0.18)          // scale 0.97 on touch-down
    public static let toggle   = Animation.snappy(duration: 0.28)          // chips, toggles, steppers
    public static let nav      = Animation.smooth(duration: 0.35)          // navigation-level changes
    public static let reveal   = Animation.smooth(duration: 0.40)          // the verdict card
    public static let fill     = Animation.smooth(duration: 0.60)          // katori levels, ghost hatch to fill
    public static let fade     = Animation.easeInOut(duration: 0.20)       // Reduce Motion replacement
    // .bouncy is never used on a clinical screen.
}
```

For the HTML prototypes: press 160 ms `cubic-bezier(0.23, 1, 0.32, 1)`; navigation 350 ms `cubic-bezier(0.32, 0.72, 0, 1)`; enter with ease-out, exit 20 % faster than enter.

### 9.2 Rules

- Every animation is interruptible and starts from the current presentation value. No `withAnimation` chains that block input; no completion-handler sequencing on clinical screens.
- Animate transform and opacity only. Never animate layout across long lists.
- No looping, shimmering, pulsing or parallax anywhere. The only continuous motion in the app is the live voice level while recording (real data) and a cooking timer counting down (real data).
- High-frequency actions (typing in search, scrolling, switching tabs, marking a medicine taken) get instant feedback and no choreography.
- Reduce Motion: movement becomes a 0.2 s cross-fade, scale effects are removed, the ghost hatch turns into fill without moving, the voice level shows as a static "Listening" label with a volume value.
- Press feedback: buttons, the accessory and tool tiles scale to 0.96 while pressed (never below 0.95), as an interruptible transition on transform only, never `transition: all`.
- Icon swaps (Read aloud to Pause, Mark taken to Taken): cross-fade the two symbols with scale 0.25 to 1, opacity 0 to 1 and blur 4 to 0, on `.smooth`; in SwiftUI, `.contentTransition(.symbolEffect(.replace))`.
- **The story in motion:** the canvas's Story page plays the core loop as one 11-second scene (`design/boards/STORY-REHEARSAL.md`): check, verdict, Log the swap, then the row lands and the plate rises. It is the reference for how these motions chain, and it uses the tokens above.

### 9.3 Verdict reveal

The heart of the product. Once per check, never looped.

1. The check runs in under 100 ms on device, so there is no fake loading state.
2. The verdict card enters from 8 points below with opacity 0 to 1, `VNMotion.reveal`.
3. The glyph scales 0.9 to 1 on the same spring, starting with the card.
4. The glyph's symbol (check, minus, cross) draws as a pen stroke (`trim` 0 to 1) over 220 ms, starting 80 ms after the card.
5. `sensoryFeedback` fires on the frame the symbol finishes: `.success`, `.warning` or `.error`. Ask first has no haptic.
6. Reason, swap and breakdown fade in 60 ms apart (a short, non-uniform stagger, the only stagger in the app; content is interactive from the first frame).

Skip today and Ask first use the same timing with no glyph scale and no stagger: serious things arrive plainly.

### 9.4 The capture surface: one container from button to row

Every way of logging food (camera, barcode, photos from the library, voice) uses one continuous surface, taken from the founder's reference film (Scanning and Camera Transition). Nothing jumps to a new screen: the button the person pressed grows into the tool, the tool becomes the confirmation, and the confirmed meal shrinks into its row. People always see where they came from and where the food went.

**Phases** (one `CaptureSurface` container, one `phase` value; every change animates on `VNMotion.nav`, about 0.4 s, critically damped):

| Phase | What the surface is | What happens around it |
|---|---|---|
| 0. Closed | The Check a meal accessory, a pen capsule above the tab bar | Normal screen |
| 1. Menu | The capsule grows upward from its own position into a white panel, inset 8 pt, corner radius concentric with the display (about 40 pt). Inside: "Check my lunch", the usual dishes as chips, then the six tools as a single column of 56-point rows, each an SF Symbol in a tile, its label and a one-line hint (Take a photo, Scan a packet, From your photos, Say it, Restaurant menu, Search dishes). A grid of icons breaks at AX5 and in Devanagari, so it is never used. Then the free-check line and a close button in the bottom-right corner | The screen behind fades to grey (saturation to 0, brightness down 6 %) and stops taking touches; tapping it closes the panel. The tab bar slides down under the panel |
| 2a. Voice | The panel's fill cross-fades to near-black and it grows to fit a recorder: an inset display holding the live transcript in Hind (recognised foods underlined in pen as they are heard; tap a word to fix it), a pen playhead needle with dots at both ends, the waveform growing to its left, a dotted line ahead of it, the timer in tabular figures whose digits roll into place, and "Listening in Hindi". Under the display, three raised round buttons with labels: Done, Pause (a small system-red dot under it while recording), Delete. Delete sits at the far end from Done and is undone from a toast ("Recording deleted. Undo"), never confirmed with a dialog | Recording starts on tap, not on hold: easier for older hands. No looping animation except the real waveform |
| 2b. Camera | The panel turns dark and grows to almost the full screen; its display becomes the live viewfinder with the circular plate guide and the size hint. A segmented control inside the card switches between Dish, Barcode and Nutrition label without going back to the menu (many Indian packets are not in barcode databases, so the label is the fallback that matters). Buttons: Flash, the shutter (a large ring), Photos | The camera session starts when the morph lands, so the morph never stutters; until then the display shows the last frame or a neutral dark |
| 2c. Barcode | Dark, medium height. The display shows the viewfinder with the playhead turned horizontal as the scan line. When a code is read the line settles on it, the barcode number rolls into place digit by digit, and the product name appears in the display. Buttons: Torch, Pause, Type it | If the code is unknown, the display says "We don't know this barcode yet" and offers Photograph the label (primary) and Type the number; Search is one of the card buttons. A blurry dish photo offers Search dishes with the search already filled in |
| 2d. Photos | Stays white and grows to fit an inline photo picker (`PhotosPicker` with the inline style, no permission needed), recent photos first | |
| 3. Confirm | On Done, the shutter or a scan, the surface cross-fades back to `surface` and grows into the large confirm sheet (dish and portion, the voice item list, or the label values) | The captured photo or transcript stays in place at the top of the sheet: it does not fly anywhere |
| 4. Verdict | The confirm sheet becomes the verdict sheet (section 9.3) | |
| 5. Logged | On Log, the verdict sheet shrinks to the height of a row and slides into its new place in "Logged today" (about 0.35 s). Only once it has landed do the plate's katoris rise to their new levels (about 0.35 s), then the centre number counts and the "Lunch logged, Undo" toast appears. One thing moves at a time, so the eye can follow it | The tab bar and the accessory return. Closing at any earlier phase reverses the same path back into the accessory |

**Why the capture tools are dark.** A dark surface lowers glare around a live camera, makes the waveform and scan line easy to see, and marks "the app is listening or looking" without a red light. It stays dark in light mode, the way the system camera does.

**SwiftUI.** One overlay above the `TabView` owns the surface; its shape is a single `RoundedRectangle(cornerRadius:style: .continuous)` whose fill, height and corner radius are driven by `phase`, with the accessory linked by `matchedGeometryEffect(id: "capture", in:)` so the capsule and the panel are one object. Content swaps inside the container with `.transition(.blurReplace)` (iOS 17). The screen behind gets `.saturation(0)` and `.brightness(-0.06)` animated on the same spring, plus `.allowsHitTesting(false)`. The waveform is a `Canvas` fed by `AVAudioRecorder` metering at 30 Hz; the transcript comes from `SFSpeechRecognizer` (on device where the language supports it).

**Every capture ends in confirmation.** No tool goes straight to a verdict: the confirm sheet always shows what was understood (dish, portion in household measures) with "Not right? Change dish" beside the name, and the verdict only appears after the person checks it. A confident verdict on a misread dish is the fastest way to lose trust.

**Feedback.** Menu opens: `.impact(weight: .light)`. Recording starts and stops: system dictation sounds plus `.impact(weight: .light)`. Shutter and successful scan: `.success`. No haptic when the surface closes.

**Accessibility.** VoiceOver focus moves into the surface on each phase change and announces it ("Recording. Double-tap Done when you have finished."). The escape gesture closes the surface, the same as the close button. Every tool and every recorder button has a visible label; nothing is icon-only. At accessibility text sizes the tool grid becomes a list and the recorder buttons stack their labels under them.

**Reduce Motion.** No growth or shrinking: each phase cross-fades in place in 0.2 s, the grey dim still applies, and the logged meal fades into its row instead of travelling.

### 9.5 Voice details

- Live transcript in `title2` (white on the dark display), word by word; a recognised dish or portion gets a pen underline that draws left to right in 180 ms.
- On Done, the recognised items appear as rows with portion pickers in the confirm sheet. Nothing is logged until the person checks the meal.
- Errors stay inside the display: "Didn't catch that. Tap Pause, then try again."

### 9.6 Photo details

1. Shutter: the frame freezes (no flash animation) and stays at the top of the confirm sheet as a 56-point thumbnail.
2. On-device recognition shows skeleton candidate rows if it takes longer than 300 ms.
3. Candidates appear with confidence words ("Likely", "Maybe"), never percentages.

### 9.7 Recipe edits

Toggling a condition chip: its edits cross-fade over 250 ms (strike undraws right to left, pen line fades, original returns to `ink`). Turning it back on draws strikes left to right. Other conditions' edits do not move.

### 9.8 Navigation and sheets

System push and sheet animations, untouched. Sheets dismiss toward their source. The camera presents as a full-screen cover; cooking mode too.

---

## 10. Haptics and sound

| Moment | Haptic | Sound |
|---|---|---|
| Verdict revealed | `.success` / `.warning` / `.error`; none for Ask first | none |
| Meal logged | `.success` (light) | none |
| Medicine marked taken | `.selection` | none |
| Chip, segmented, stepper | `.selection` | none |
| Capture menu opens | `.impact(weight: .light)` | none |
| Recording starts and stops | `.impact(weight: .light)` | system dictation start and stop sounds |
| Shutter fires, barcode read | `.success` | the system shutter sound where the region requires it |
| Cooking timer done | `.success` | a short chime, plays even in silent mode only if the person allowed timer alerts |
| Urgent help | none (do not alarm) | none |

Never a haptic for scrolling, typing, or anything repeated more than a few times a minute.

---

## 11. Accessibility (release blockers)

- **AX5 without loss.** Every screen works at AX5 with no essential information truncated. Horizontal stacks switch to vertical at accessibility sizes (`ViewThatFits` or `dynamicTypeSize.isAccessibilitySize`). The verdict glyph and word stack vertically; button rows stack; the plate shrinks and gains its text list.
- **VoiceOver.** Labels, values and hints on every element; logical order (verdict before reason before swap before breakdown); the plate as a list of nutrients; charts with audio graphs and text summaries; meal rows read "Lunch, 1:05 PM. Rajma chawal. Have less."; custom actions for swipe actions ("Delete", "Edit portion").
- **Read aloud** on every verdict, explanation and cooking step, in English or Hindi, with `AVSpeechSynthesizer` and the voice chosen in Settings (default `en-IN` and `hi-IN`). The read-aloud button reads verdict, decided by, reason and swap in that order, at the person's chosen rate.
- **Colour independence.** Every verdict has shape plus word plus colour. Katori states have a text cue. Selection has a check.
- **Bold Text, Increase Contrast, Reduce Transparency, Smart Invert, Voice Control, Switch Control** all tested; every button has a visible label Voice Control can say.
- **Targets** at least 44 × 44; main actions 56. Controls drawn smaller keep a 44-point hit area: chips and unit chips (36 tall) extend 4 points above and below, and inline text actions ("Change", "More options", "Not right? Change dish") extend to at least 44. Neighbouring hit areas never overlap, so chip rows keep an 8-point gap. No gesture-only actions; every swipe has a button or menu twin.
- **Icons** follow the text beside them: 1.5-point strokes next to regular text, 2-point next to semibold, the selected tab, button labels and the medicine times. One symbol per meaning; states come from colour, never separate artwork.
- **Photos** (the person's own, in the picker and the confirm sheet) carry a 1-point outline at 10 % black, or 10 % white in dark mode, so pale plates never melt into the surface.
- **Language.** The in-app language switch sets `\.locale` and the string bundle independently of the system language; VoiceOver uses the matching voice; layout direction stays left to right for both.
- **Cognitive load.** One primary action per screen. Plain words. No time limits except the toast's undo (which is also in the meal's menu afterwards).

---

## 12. Copy voice and Hindi

Plain, warm, short. Written for a 62-year-old reading in her second language.

- Buttons start with a verb: "Check this meal", "Log it", "Ask Dr Mehta".
- Every verdict states its reason in one line and offers a swap: "Have less: half a katori of rajma, boiled twice. Decided by kidney health."
- Errors say what happened and what to do.
- Titles name the context. No greetings, no exclamation marks, no "AI-powered", no "Oops".
- Sentence case. No middle-dot-joined metadata (use commas or separate lines).
- Use household measures first (katori, roti, piece, glass), grams on request.
- Name people the way the user does: Priya's app says "Mummy" if that is the name she gave.
- Never say "you should", "you must" or "bad food". Food is never bad; a portion is right or wrong for today.

### 12.1 Verdict sentence template

`<Verdict word>: <swap or portion>. Decided by <condition>.` then the reason: `<Food> is high in <nutrient>, and <evidence with date>.`

Examples (sample data):
- Go ahead. "Go ahead: 2 idli with sambar. Within every budget today."
- Have less. "Have less: half a katori of rajma, boiled twice. Decided by kidney health. Rajma is high in potassium, and yours was 5.2 on 9 November."
- Skip today. "Skip today: this salt substitute is made of potassium. Decided by your kidney health and telmisartan. Use a pinch of regular salt within today's sodium budget instead."
- Ask first. "Ask first: your kidney and liver guidance disagree about protein. We've added this to your questions for Dr Mehta."

### 12.2 Hindi

Written natively, polite and gender-neutral (आप forms, imperatives like खाइए instead of gendered verbs). Every Hindi string carries a `Localizable.xcstrings` comment `NEEDS NATIVE REVIEW` until a native editor signs it off.

| English | Hindi (draft, needs native review) |
|---|---|
| Today, Kitchen, Health, Family | आज, रसोई, सेहत, परिवार |
| Check a meal | खाना जाँचें |
| Go ahead | खाइए |
| Have less | कम खाइए |
| Skip today | आज नहीं |
| Ask first | पहले पूछिए |
| Decided by kidney health | किडनी की सेहत के आधार पर |
| Log it | दर्ज करें |
| Read aloud | पढ़कर सुनाएँ |
| Ask a doctor | डॉक्टर से पूछें |
| Use this swap | यह बदलाव अपनाएँ |
| katori, roti | कटोरी, रोटी |
| potassium left today | आज बचा पोटैशियम |
| Rhythm | नियम |
| Hold to speak | दबाकर बोलिए |

Nutrient names stay as familiar loanwords in Devanagari (कार्ब्स, पोटैशियम, सोडियम, प्रोटीन); units stay Latin (mg, g) because that is how lab reports in India print them.

---

## 13. First run: the onboarding worksheet (FLOW)

Most people who install an app never return the next day, so first run is the whole product for most of them. Four checks apply to every screen:

1. **The first screen sells the outcome**, not the app.
2. **Give before you ask.** A real check happens before medicines or reports are requested.
3. **Every question changes something** the person can see.
4. **Plans come right after a win**, never before one, and never next to a verdict.

### 13.1 The worksheet

| # | Screen | They get | We ask for | Event (no health values) |
|---|---|---|---|---|
| A1 | Welcome | A real verdict playing on a real dish ("Rajma chawal: Have less. Decided by kidney health.") and the language choice up front | Language (English / हिन्दी) | `onb_welcome_viewed`, `onb_language_set {lang}` |
| A2 | Who is this for | The rest of first run speaks to them ("your" or "Mummy's") | Me, or someone I care for (and what they call that person) | `onb_role_set {role}` |
| A3 | Conditions | The plate draws one katori for each condition they tick, live: diabetes adds carbs, kidney adds potassium, protein and fluid, blood pressure adds sodium | Conditions (searchable, plain names, "Something else") | `onb_conditions_set {count}` |
| A4 | First check (new) | A real verdict on a dish they eat often, using standard limits, clearly labelled "Using standard limits for now" | Pick a usual dish (chips plus search) | `onb_first_check {verdict_kind}` |
| A5 | Medicines | Food and medicine checks switch on; the count is shown ("2 food rules now on") | Scan a prescription or type names; confirm each brand-to-generic match | `onb_medicines_added {count, method}` |
| A6 | Lab reports | Budgets tuned to their own numbers | Scan pages or import a PDF | `onb_labs_started {method}` |
| A7 | Confirm values | Control: nothing is used until confirmed; each value shown beside the page it came from | Confirm or correct each value | `onb_labs_confirmed {count, corrected}` |
| A8 | Doctor's targets (optional) | The doctor's word overrides defaults, shown in pen with their name | Any targets the doctor gave | `onb_targets_added {count}` |
| A9 | Food habits | Swaps and recipes from their own kitchen | Diet pattern, Jain, regional cuisine, usual meal times | `onb_habits_set` |
| A10 | Your daily budgets | The personalised plan: each budget with why, source and who set it | Review (edit only within clinician targets) | `onb_budgets_viewed` |
| A11 | Medicine reminders (pre-permission) | Reminders at the times they entered | Continue or Not now, then the system prompt | `perm_notif_prompted`, `perm_notif_result {granted}` |
| A12 | Plans | An honest comparison; Free stays a full, safe product | Continue with Free, or try Plus | `paywall_viewed {source: onboarding}` |
| | Today | The plate, ready for the next meal | | `onb_completed {screens_seen, skipped}` |

Skips: A5 to A9 each have "Skip for now". Skipping never blocks the app; the plate labels anything still using defaults ("Standard limit. Add a report to make this yours."). If A2 is "Someone I care for", A11 becomes caregiver alerts plus reminders for that person, and an invite step is offered on Family later (never forced).

The caregiver invite and HealthKit are **not** in first run. The invite appears when the person opens Family; HealthKit when they open Readings or tap Connect Apple Health (section 14).

Track one event per screen and read the funnel weekly. Fix only the biggest drop. Any screen that gives nothing gets moved or cut.

---

## 14. Permissions and notifications (NOTIFY)

Each system prompt gets one chance; a "Don't Allow" can only be undone in Settings. So every permission is asked at the moment its feature is used, after our own screen explains it. Nothing is asked at launch.

### 14.1 Permission map

| Permission | Asked when | Our screen first | Buttons on our screen | Purpose string (Info.plist), draft |
|---|---|---|---|---|
| Notifications (reminders) | Right after the first medicine is confirmed (A11 or later in Health) | "Remind you when it's time for your medicines?" / "At 8:00 AM and 9:00 PM, the times you entered. Nothing else unless you turn it on." | Continue, Not now | n/a |
| Notifications (caregiver) | When a caregiver accepts an invite | "Get alerts about Mummy?" / "Only when she logs a Skip today meal or a lab result is out of range. Usually once or twice a week." | Continue, Not now | n/a |
| Camera | First tap on Take a photo, Scan a prescription, Scan a report or Scan a packet | "Use the camera to check food and read reports" / "Photos are read on this iPhone. Nothing is uploaded." | Continue (only) | "VeenaAI uses the camera to recognise dishes and read prescriptions, lab reports and food labels. Photos are processed on this iPhone." |
| Microphone and speech | First hold on Hold to speak | "Say what you're eating" / "Speak in Hindi or English. What you say is turned into text on this iPhone when possible." | Continue (only) | Microphone: "VeenaAI listens while you hold the button so you can say what you're eating." Speech: "VeenaAI turns what you say into a list of foods. This happens on your iPhone when your language supports it." |
| Photos | Never: `PhotosPicker` runs out of process and needs no permission | none | n/a | n/a |
| Health (HealthKit) | Tap Connect Apple Health in Readings, or the optional card on Health | "Bring in your blood pressure, glucose, weight and steps" / lists exactly what is read and that nothing is written without asking | Continue (only), then Apple's own sheet with per-type switches | Share: "VeenaAI reads blood pressure, blood glucose, weight and steps to place your readings next to your meals and lab results." Update: "VeenaAI saves blood pressure and glucose readings you enter, if you allow it." |
| Contacts | Never: invites go through the share sheet as a link | none | n/a | n/a |
| Location | Never needed | none | n/a | n/a |
| Tracking (ATT) | Never: VeenaAI does not track | none | n/a | n/a |
| Face ID | When the person turns on App lock in Settings | none (the toggle itself explains) | n/a | "Use Face ID to open VeenaAI so your health information stays private." |

Our screen follows the rule from Apple's guidance quoted in NOTIFY: for camera, microphone and Health there is one button, labelled Continue, and no cancel; it never says Allow. Navigation back stays available. For notifications, Not now is offered because it keeps the one system prompt for a better moment.

Test before release: delete the app, install it, and count the seconds to the first system prompt. The answer should be "never, until I tap something".

### 14.2 Notification categories

Notifications are for medicines and caregivers. Everything else is opt-in and rare.

| Category | Default | Interruption level | Budget | Example (sample) |
|---|---|---|---|---|
| Medicine reminder | On after consent | Time Sensitive (the person scheduled it) | As scheduled | "Amlodipine 5 mg, 9:00 PM." Actions: Taken, Snooze 15 minutes |
| Caregiver alert | On after consent | Time Sensitive | Real events only; delivered within one minute | "Mummy logged a Skip today meal: lite salt. Tap to see why." |
| Lab follow-up | Off | Passive | At most one a month | "Your doctor asked for a potassium test this month. Add the report when you have it." |
| Evening summary | Off | Passive | One a day, at the time chosen | "Thursday: potassium stayed under your limit." |
| Rhythm at risk | Off (opt-in, flagged) | Passive | At most one a week | See section 15.4 |

Rules: quiet hours apply to everything except medicine reminders the person scheduled inside them and urgent help events, which always come through; a caregiver can also turn on "Safety alerts during quiet hours" so a Skip today alert does not wait until morning (default off, an open decision); no marketing pushes ever; no notification mentions a lab value or a condition on the lock screen unless the person turned on detailed previews (default previews say "Medicine reminder" or "Alert about Mummy"). Notification channel health is a release metric: the share of people who turn notifications off within 30 days is watched alongside retention.

---

## 15. Rhythm: the streak, rebuilt for chronic illness (STREAK)

### 15.1 The filter

**Why does a streak work in Duolingo?** The daily action is small (one lesson), practice compounds, and losing a visible count is a mild sting that brings people back.

**Why might it not work here?**
- If the streak counted eating well, it would reward hiding a Skip today meal or not logging at all. That corrupts the data the safety engine depends on and the record caregivers trust.
- Chronic illness has hospital stays, fasting days (Ekadashi, Navratri, Ramzan), weddings and bad weeks. A daily count that breaks punishes people for being ill.
- Loss aversion around health becomes shame, especially for an older user, and shame makes people stop opening the app.
- The notification channel belongs to medicines and caregiver alerts. A streak nag that competes with "take your telmisartan" is a safety problem.
- Points, badges, flames and leaderboards are banned on clinical screens, and comparing two people's illnesses is unkind.

**What would we have to change?** Count the act of checking, never the verdict. Make it weekly with a goal the person picks. Build forgiveness first. Keep it off clinical screens. Notify rarely and only when it is truly at risk. Measure it, and remove it if day-7 retention does not move.

### 15.2 The rules, in order

1. **One small action counts.** A day counts when the person checks or logs at least one meal. A Skip today verdict counts exactly as much as a Go ahead: checking before eating is the behaviour. A logged fasting day counts.
2. **Forgiveness first.** The goal is weekly: 3, 5 or 7 days a week (default 5), so up to two missed days cost nothing. **Pause** covers hospital stays, travel or illness for up to 14 days at a time, any number of times, never bought and never limited by plan. Pausing never breaks the run.
3. **Notify only when it's at risk** (opt-in): see 15.4.
4. **No points, badges, flames, levels or leaderboards.** No comparison between people. No confetti. Reaching the weekly goal changes one line of text.
5. **Behind a flag.** `FeatureFlags.rhythm`, assigned to half of new users at install. Day-7 and day-30 retention are compared between the halves.

### 15.3 How it looks and where it lives

- **Where:** the evening Day summary (bottom group), the Week screen, a Rhythm detail screen, Settings (goal and reminder), and a caregiver's view only if the person shares it. **Never** on Today's plate, a verdict, a lab result, a medicine screen or urgent help.
- **The row:** seven side-view katoris, Monday to Sunday (section 7.7). Counted days filled `ink2`, upcoming days outlined, paused days lidded.
- **One quiet beat:** when the row appears, the counted katoris fill once, left to right (each 420 ms, 60 ms apart, all settled within 900 ms). It plays once per screen visit, never loops, and is the same whether the week is steady or quiet, so it rewards checking, not eating well. Reduce Motion: a 0.2 s fade.
- **The words:** "Checked before eating on 4 of 5 days this week." Below: "Steady for 6 weeks." When the week's goal is met: "This week is steady." When a week is missed: "Last week was quieter. This week starts fresh." Never "You broke your streak", never "Don't lose it".
- **Rhythm detail:** the current week, a 12-week history as rows of small katoris, the goal picker (3, 5, 7), Pause with dates, and the reminder switch. A footnote: "Rhythm counts checks, not what the verdict was. Checking a meal you then skip counts."
- **Hindi:** नियम ("Checked before eating on 4 of 5 days" → "इस हफ़्ते 5 में से 4 दिन खाने से पहले जाँचा"), needs native review.

### 15.4 The at-risk notification

Sent only if all are true: the person turned it on; this week's goal is still reachable only if today counts; today has no check yet; it is at least an hour before their usual dinner time; no medicine reminder fires within 30 minutes; it is outside quiet hours; the person has not marked themselves unwell or paused; and no rhythm message was sent in the last 7 days.

Seven messages, rotated, never the same one twice in a row (drafts, sample):
1. "One check before dinner keeps this week steady."
2. "Dinner tonight? Check it first and the week is done."
3. "You've checked on 4 days this week. Tonight makes 5."
4. "A quick photo of dinner is enough for today."
5. "Your week is one check away from steady."
6. "Checking takes a few seconds. Tonight counts."
7. "Before dinner: one check, and the week is yours."

### 15.5 What to measure, and when to kill it

- Day-7 and day-30 retention, flag on versus off, for new users. The one number.
- Weeks met versus missed, and pauses used: is the forgiveness being used?
- Rhythm notifications turned off, and all notifications turned off, flag on versus off: protect the channel.
- Safety guard: the share of checks that end in Skip today must not drop in the flag-on group (a drop would suggest people avoid checking risky meals).

If day-7 retention is flat after four weeks of data, remove Rhythm.

---

## 16. Screen inventory and specs

Numbers follow the master prompt (1 to 50); letters give the group. Each spec lists purpose, content, actions, states and accessibility. "States" always covers empty, loading, error, offline and populated; only the ones that differ from section 8.6 are written out. Board names refer to the v2 design canvas.

### A. First run and profile

**A1. Welcome** (screen 1). Purpose: sell the outcome in one look. Content: the plate in its Welcome form on a `penDeep` band, a sample verdict card ("Rajma chawal. Have less. Decided by kidney health.") playing its reveal once; headline "One answer for every meal, checked against all your conditions."; one line "Diabetes, kidney disease, blood pressure and your medicines, together."; the language segmented control (English / हिन्दी) at the top. Actions: Get started (primary), I already have an account (plain). States: offline works fully. A11y: the sample verdict is read as "Example: Rajma chawal, Have less, decided by kidney health."

**A2. Who is this for** (2). Two large choice rows: "Me" and "Someone I care for". Choosing the second reveals "What do you call them?" (Mummy, Papa, Nani, or a name). Every later screen uses that name. Actions: Continue. A11y: radio group semantics.

**A3. Conditions** (3). Searchable list grouped as "Common" (Type 2 diabetes, Prediabetes, High blood pressure, Kidney disease, Dialysis, High cholesterol, Fatty liver, Heart failure, Thyroid, Gout, PCOS, Anaemia) and "Something else" (free text). A live plate at the top adds a katori for each nutrient a condition brings, with a one-line caption ("Kidney disease adds potassium, protein and fluid."). Kidney disease asks its stage as a follow-up (Stage 1 to 5, Dialysis, Not sure). Module honesty under each: "Full guidance" or "Safety rules now, full guidance from April 2027". Actions: Continue (enabled after one). A11y: each row toggles with a check; the plate change is announced.

**A4. First check** (new). "Try it on something you eat often." Chips of common dishes in the chosen cuisine (Rajma chawal, Idli sambar, Poha, Dal roti, Masala chai) plus search. Picking one shows a full verdict using standard limits, with a banner "Using standard limits for now. Add medicines and reports to make this yours." Actions: Make it mine (continue), Try another dish. A11y: as the verdict screen.

**A5. Medicines** (4). Two ways: Scan a prescription (VisionKit document camera after the camera pre-screen) and Type a name. Typed or scanned brands map to generics ("Glycomet 500 → metformin 500 mg"), each shown as a row to confirm or correct. Empty: "No medicines yet." Error: "We couldn't read this prescription. Try again in brighter light, or type the names." A11y: each match row reads brand, generic, strength and "confirm" action.

**A6. Lab reports** (5). Scan pages or Import a PDF. A plain list of what will be looked for (HbA1c, fasting glucose, creatinine, eGFR, potassium, sodium, phosphorus, LDL, blood pressure). Loading: per-page skeleton rows while on-device OCR runs.

**A7. Confirm values** (34, also used here). The scanned page on top, extracted values below, each with value, unit, date and Confirm / Edit. Low-confidence values are flagged with the reason ("The scan was blurry here"). Footer: "Nothing is used until you confirm it." Primary: Confirm 4 values. A11y: the page image has a summary; each value row is one element with actions.

**A8. Doctor's targets** (6). Optional. "Did your doctor give you any limits?" Rows: nutrient, limit, per day or per meal, set by (doctor's name), date. Entered values render in pen with the doctor's name. Footer: "Your doctor's targets always win over standard limits."

**A9. Food habits** (7). Diet pattern (Vegetarian, Eggetarian, Non-vegetarian), Jain switch, regional cuisine (North Indian, South Indian; more later), usual meal times (four time pickers with sensible defaults).

**A10. Your daily budgets** (8). One row per nutrient: the budget, "why" in one line, the source ("Dr Mehta, 12 Oct" in pen, or "KDIGO 2024 standard" in ink2), and an Edit button that only allows values inside clinician targets. A mini plate shows the five katoris at zero. Actions: Looks right.

**A11. Medicine reminders** (9). The notification pre-permission screen (section 14.1). For caregivers, "Alerts about Mummy" plus her reminders.

**A12. Plans** (44, first-run form). Section 16.G.

### B. Today

**B11. Today** (11). The home. Content, top to bottom: large title "Today" with the date beneath and the person avatar at the right of the title row (as Apple Health does); the plate card (plate, a one-line state cue when a katori is near or over, and a provenance row "Budgets set from your report of 9 November"); the next meal card ("Room for lunch", "around 1:15 PM"; the deciding nutrient's room as a stamped figure with its unit, "600 mg potassium", and the other two that matter on one quiet line beneath, "70 g carbs · 700 mg sodium"; no button of its own. Not three equal stat columns: the hierarchy says which number decides); "Logged today" grouped list of meal rows with verdict glyphs; "Medicines" group with due doses and Mark taken; at most one insight row ("Potassium was 5.2 on 9 Nov. Today's budget comes from that report."); the Check a meal accessory and tab bar. Empty (first day): empty plate, "Nothing logged yet today. Check your first meal and the plate fills as you go." Offline: banner. Error: never blocks; a failed sync shows on Family, not here. A11y: plate as list; next-meal card's numbers read as a sentence; the accessory reads "Check a meal for Kamla".

**B12. Nutrient detail** (12). One katori opened: the large figure ("380 mg left") with "1,620 of 2,000 mg used"; the range band if a lab applies ("Blood potassium 5.2 on 9 Nov, range 3.5 to 5.0"); "What used it" list (meals with amounts); "Why 2,000 mg" with source and setter in pen; "Foods with room today" as gentle suggestions (from the same cuisine). Empty: "Nothing has used potassium yet today."

**B13. Day summary** (13, evening). Title "Thursday". Per condition, one plain sentence each: "Kidney health: potassium stayed under your limit; lunch came close." "Diabetes: carbs were spread across your meals." "Blood pressure: sodium was within budget." Medicines: "3 of 3 taken." Then the Rhythm group (flag on). No score, no grade, no stars. Action: See the week.

**B14. Week** (14). Segmented nutrient picker; Swift Charts bars per day with the budget as a dashed line and lab results as pen points on the same timeline; a text summary above the chart; list of days below with each day's meals count and katori states; Rhythm row (flag on). Empty (first week): "Your week fills in as you log meals."

### C. Log and check (the core loop)

**C15. Capture menu** (15). Phase 1 of the capture surface (section 9.4), opened from Check a meal: the accessory grows into a white panel over a greyed screen. Title "Check my lunch" (or "Check Mummy's lunch"). "Your usual" chips (one tap re-checks a usual dish at its usual portion). Six tools as a single column of 56-point rows, each an SF Symbol tile, a label and a one-line hint: Take a photo, Scan a packet, From your photos, Say it, Restaurant menu, Search dishes. Free plan line: "1 full check left today. Safety checks always run." Close button bottom right; tapping the grey screen also closes. A11y: focus moves to the title; each row is a button with its label and hint; rows grow with Dynamic Type and never truncate.

**C16. Photo capture** (16). Phase 2b: the panel turns into a dark, almost full-screen device card. Its display is the live viewfinder with a circular plate guide ("Fit the plate inside the circle") and the hint "Keep a katori or spoon in view for size". Buttons under the display: Flash, the 72-point shutter, Photos. On capture: the frame freezes and the surface becomes the confirm sheet; skeleton candidates over 300 ms. Error: "Too dark to see the food. Turn on a light or use Flash."

**C17. Confirm dish and portion** (17). The confirm sheet (phase 3). Top: the photo thumbnail, "Lunch, 1:12 PM", the dish name and "Not right? Change dish" (opens Search with the name filled in). A live-check well: a This meal / Today switch, the plate-level verdict ("Have less for this plate") and the ghost-portion katoris, all updating as amounts change. "On your plate": one row per dish (rajma, rice, salad) with its Hindi name and its own glyph and word; the main dish shows the photo's estimate as a range ("The photo shows 1 to 1½ katori. How much will you eat?"), measure chips (katori, spoon, glass, piece; roti for breads) and a 56-point stepper in half steps. When a different amount would change the verdict, a line says so at the exact amount ("At 1½ katori it becomes Skip today"): this is the one clarifying question of the engine's uncertainty rule, answered by the stepper. Then "Add a dish", and the time row "Now, 1:12 PM" with "I ate this earlier" (native date and time picker; caregivers often log after the fact). Primary: Check this meal (56). A11y: the verdict well is a live region that announces a change of verdict; steppers are adjustable elements; tested in Hindi at AX5 (board portion-hi-ax5).

**C18. Barcode and label** (18). Phase 2c: a dark device card with the viewfinder and a horizontal pen scan line; when the code is read the line settles on it, the number rolls into place and the product name appears. The Dish / Barcode / Label switch sits inside the card. Unknown barcode: "We don't know this barcode yet. Many local packets aren't listed. The nutrition label works just as well." with Photograph the label (primary) and Type the number. The result is the confirm sheet: product, serving size, "Not right? Change product", and per-serving nutrients, each confirmed by the person ("Potassium isn't on this label. We'll use a typical value: 210 mg, marked as estimated."). Primary: Check this.

**C19. Menu scan** (19). Photograph a restaurant menu. Results: "Best for you here" with the top three Go ahead choices first, then every recognised dish with its verdict glyph and word, grouped by verdict. Footnote: "Restaurant dishes vary. Checked at a typical portion." Offline: menu reading needs the connection; the screen says so and offers Search dishes instead.

**C20. Voice log** (20). Phase 2a: the dark recorder card (section 9.4): live Hind transcript with pen underlines on recognised foods ("Tap a word to fix it"), the pen playhead and waveform, the rolling-digit timer, "Listening in Hindi", and Done, Pause (small system-red dot while recording), Delete (undoable from a toast). Tap to start, Done to finish. Then the confirm sheet lists the items with steppers, the time row and Check this meal. Error inside the display: "Didn't catch that. Tap Pause, then try again."

**C21. Search** (21). Search field with Hindi and English names and spelling variants ("rajma", "राजमा", "rajmah"). Rows show the dish, its other name, and a 16-point verdict glyph for a typical portion. Results within 50 ms. Empty query: recent and usual dishes. No results: "No dish called 'rajmha'. Did you mean rajma?" plus "Add it as a new dish".

**C22. Verdict** (22). Content: dish header (thumbnail, name, portion, Change); the verdict block (glyph 64, word in largeTitle in its text colour, "Decided by kidney health"); the one-line reason; the swap well ("Try instead" with a Go ahead glyph, Use this swap); ghost portion row ("If you eat this"); per-condition breakdown (expandable grouped list: each condition with its glyph, the nutrient and the numbers); medicines ("No conflicts with your 6 medicines", or the conflict); confidence ("Portion from the photo: 1 to 1½ katori. Checked at the larger portion. Confidence: medium."); rule version in the footer ("Rules 2026.11.2"). Actions depend on the verdict, and the primary is always the safest sensible next step: Go ahead → Log it (primary, 56); Have less → Log the swap (primary) and Log as it is (secondary); Skip today → See safer options (primary) and I already ate it (plain); Ask first → Add to questions for Dr Mehta (primary). Read aloud sits in the sheet's toolbar as a labelled capsule; "Ask Dr Mehta about this" is the last row of the breakdown. "More options" in the swap well opens Swap suggestions. Serious mode for Skip today and Ask first: no Veena mark, no stagger, no celebration. A11y: verdict, decided by, reason and swap as the first four VoiceOver stops; Read aloud speaks the same order.

**C22b. Verdict, Skip today from a safety rule.** As C22 with an extra line "This is a safety rule. It applies whatever today's budgets say." The swap well offers a safe alternative. Actions: See safer options (primary), I already ate it (plain; logs the meal truthfully and, if sharing is on, alerts the caregiver; never shames).

**C23. Swap suggestions** (23). Safer alternatives from the same cuisine and meal, each a row with its verdict glyph, word and one-line why; filter chips (Same meal, Under 20 minutes, From my recipes). Tapping a row opens its verdict.

**C24. Ask first** (24). Rounded-square glyph in `ask`, "Ask first", the conflict in one sentence, both guidance values side by side with their sources, "Only your doctor can set this." Actions: Add to questions for Dr Mehta (primary), I have a target from my doctor (secondary, opens doctor's targets). No Veena mark.

### D. Kitchen

**D25. Kitchen home** (25). Large title "Kitchen". Cuisine segmented control (North Indian, South Indian); meal chips; "Under 30 minutes" toggle chip. A featured card ("Tonight: lauki chana dal", its verdict, "3 kitchen edits for you"), then grouped lists by meal with verdict glyphs, time and edit count. Rows into Week plan and Shopping list. Free: "3 recipes this week on Free" as a footer, never a lock icon over food.

**D26. Recipe card** (26). The signature card (section 7.4) with toggles, ingredients with pen edits, method steps (pen-added steps marked), nutrients per serving against today's budget, servings stepper. Actions: Cook this (primary), Add to plan, Log after cooking.

**D27. Conditions toggle** (27). The recipe card with one condition switched off: its edits gone, the original lines back in ink, the footnote visible.

**D28. Cooking mode** (28). Full-screen, one step per screen, step text in title (28) or larger, "Step 3 of 7", the kitchen's note in pen when the step was edited, a timer button ("Start 10-minute timer", which also starts a Live Activity), Read aloud, Back and Next as two 56-point buttons, "Say 'next' to continue" with a mic indicator when hands-free is on. Screen stays awake.

**D29. Week plan** (29). A list with a section per day and meal slots; recipes dragged between days (`onMove`) or added with a button; every move also available through a menu. Action: Make a shopping list.

**D30. Shopping list** (30). Grouped by aisle (Vegetables, Dals and grains, Dairy, Spices and oil); checkboxes; quantities in household units; Share as text (share sheet, WhatsApp-ready plain text preview).

**D31. Family meal** (31). One dish for the household: each person with their portion and swap ("Papa: 1 katori, no extra salt at the table, 1 roti"; "Sunita: 1½ katori, 2 roti"). Action: Log for everyone (logs each person's portion to their own day, where they share with this account).

### E. Health

**E32. Health home** (32). Next appointment card (Dr Mehta, nephrology, Wednesday 2 December, 10:30, Prepare for the visit); latest labs with mini range bands; conditions with module status; medicines (count, next dose); doctor's targets; readings; Connect Apple Health card (dismissible).

**E33. Lab result** (33). Plain takeaway first ("Above your range. This is why your potassium budget is 2,000 mg a day."), the range band large, history chart, "What it changes in your budgets", the source report and date, Delete or correct.

**E34. Lab upload review** (34). As A7, reachable any time from Health.

**E35. Medicines** (35). List grouped by time of day, each with generic, brand, strength, schedule, a reminder switch and a "food rules" count. Add medicine.

**E36. Medicine detail** (36). Generic and brand, what it is for in plain words (from the reviewed medicine file), "What to know about food" (the interactions VeenaAI checks, each a row), reminders, and "VeenaAI never changes doses. Talk to your doctor before stopping or changing a medicine."

**E37. Conditions** (37). Each condition with stage, diagnosed date and an honest module status ("Full guidance" / "Safety rules only. Full kidney guidance arrives in April 2027.").

**E38. Doctor visit prep** (38). Questions collected from Ask first and added by the person (reorderable), recent trends (three mini charts), recent verdict counts, "Create a one-page PDF" (PDFKit) to share or print.

**E39. Readings** (39). Blood pressure and glucose, from HealthKit or entered by hand; a chart and a list; Add reading; Connect Apple Health (pre-permission).

### F. Family

**F40. Family home** (40). "People you look after" (cards with mini plate, last check and alerts), "People who can see your information" (with what each can see), Invite someone.

**F41. Caregiver view of a person** (41). "Mummy's today": the plate, recent verdicts, alerts, medicines taken; a permission line ("You can see Mummy's meals and alerts. Editing her medicines is off."). The Check a meal accessory reads "Check a meal for Mummy".

**F42. Invite and permissions** (42). Granular switches written in plain words, each with one plain sentence under it saying exactly what the other person will see or get ("See her meals and verdicts", "Get alerts", "See lab results", "See medicines", "Edit her conditions and medicines"), revocable any time, consent time stamps; invite by link through the share sheet.

**F43. Alerts** (43). A list of caregiver alerts (Skip today meals, out-of-range lab results, missed medicines if allowed) with time and why; quiet hours; per-type switches.

### G. Account, plans and safety

**G44. Plans and paywall** (44). Free and Plus side by side, honest: Free has every safety rule, urgent help, medicine checks, read-aloud, three full checks a day and a few recipes a week; Plus has unlimited checks, the full kitchen, week plans, doctor-visit PDFs and family sharing. Prices come from StoreKit ("₹1,999 a year" in India). Trial statement in full. Restore purchases, Manage subscription. A line at the top: "Safety checks, urgent help and medicine warnings are free, always." Family and Care plans appear only behind their flags. Never shown on a clinical screen or during a check.

**G45. Settings** (45). Language, text size (with a live preview of a verdict at that size), read-aloud voice and speed, units, quiet hours, notifications by category, Rhythm (flag on), App lock, Privacy and data, About the evidence, Help and feedback.

**G46. Privacy and data** (46). What is stored where, in plain words; who can see what (per person); Export all data (JSON and PDF, offline); Delete account and data (confirmation dialog, offline); consent history; grievance contact (DPDP Act).

**G47. About the evidence** (47). Where rules come from (named guidelines with years), the rule version, sign-off by specialists (names and dates once real), how verdicts are decided in four plain steps, and "Report a correction".

**G48. Urgent help** (48). Triggered by red-flag text in a question or log ("chest pain", "very low sugar", "can't breathe"). Stops the check. Title "Get help now", one line on why ("You mentioned chest pain."), Call 112 (56, the system emergency red `sos`, the iOS Emergency SOS convention and the only red button in the app), Call Priya, Call Dr Mehta, "While you wait" steps (clinically reviewed copy only), Show my medical information. No verdict, no Veena mark, no haptic.

**G48b. Rhythm detail** (new, flag). Section 15.3.

**G49. States.** Every screen's empty, offline and error state per 8.6; the canvas shows Today empty, Today offline and a lab scan error as references.

**G50. Widgets and Live Activity.** Section 17.

---

## 17. Widgets, Live Activity and App Intents

- **Small widget:** the plate in miniature (three katoris maximum, the centre figure: "380 mg potassium left"). Tap opens Today.
- **Medium widget:** the plate plus the next meal line and the next medicine ("Telmisartan, 9:00 PM").
- **Lock screen, circular:** a katori glyph with "Check"; opens the camera check directly (App Intent `CheckMealIntent`).
- **Lock screen, rectangular:** next medicine and time.
- **Live Activity:** cooking timers from cooking mode ("Second boil, 8:42 left"), in the Dynamic Island and on the lock screen. No Live Activity for anything clinical.
- **Widget tinting:** every widget works in tinted and clear modes; the plate is drawn with template rendering so the system can tint it.
- **App Intents and Shortcuts:** Check a meal, Log my usual breakfast, Read today's plate aloud ("Hey Siri, what's left on my plate today?" answers with the centre figure and the nearest-limit nutrient).
- Widgets never show a verdict colour without its shape and word, and never show a lab value on the lock screen unless detailed previews are on.

---

## 18. Anti-slop checklist (run on every screen)

From the brief, plus VeenaAI-specific checks:

- [ ] No gradients except the plate rim's tone shift inside one neutral.
- [ ] No glassmorphism except system materials on bars, the accessory and sheets.
- [ ] No glows, coloured shadows, blobs or decorative illustrations.
- [ ] No emoji, no sparkles, no "AI-powered" labels, no magic wands.
- [ ] No purple. Pen blue appears only on actions, selection, links, edits and clinician targets.
- [ ] No all-caps or letter-spaced labels. No italics for emphasis.
- [ ] No middle-dot-joined metadata.
- [ ] No identical card grids: grouped lists by default, cards only for hero blocks, varied sizes where cards repeat.
- [ ] No exclamation marks. No greeting headlines. Titles name the context.
- [ ] No streaks, badges, points or confetti; Rhythm stays off clinical screens.
- [ ] Numbers in one format, tabular digits, Indian grouping, units after a space.
- [ ] Copy is plain, specific, sentence case, verbs first on buttons.
- [ ] A verdict colour never appears without its shape and word.
- [ ] Every katori state has a text cue.
- [ ] One primary button per screen.
- [ ] Hindi fits at AX3 without clipping.
- [ ] Serious mode on Skip today, Ask first and urgent help: no guide mark, no stagger, no celebration.
- [ ] Template check: swap the name for another health app. If the screen still fits, push the plate, the verdict shapes, the pen and the copy harder.

---

## 19. Definition of done (every screen)

Builds with zero warnings; light, dark and AX5 screenshots reviewed; Hindi strings present and fit at AX3; VoiceOver walkthrough passes in the intended order; empty, loading, offline and error states designed; no hitches when scrolling or opening it (Instruments, iPhone 12); anti-slop checklist passes; copy follows section 12; every number on screen traces to a named source or carries the sample-data label in debug builds.

---

## 20. Open decisions for the founder

1. Confirm the four contrast fixes and the glyph symbol colours (0.3, items 1 and 2).
2. Confirm the onboarding order with the added first check and HealthKit at the moment of use (0.3, item 3).
3. Confirm one plans screen at the end of first run (0.3, item 4) and the free trial length (the boards show one week as a placeholder).
4. Confirm Rhythm instead of a streak, behind a flag for half of new users (section 15).
5. Free plan check limit: when three full checks are used, the log sheet says so before the next check, and safety checks still run. Is a partial check (safety rules only) acceptable as the free fourth check?
6. Recipe photography: commission real top-down photographs on steel thalis, or stay typographic at launch (the boards are typographic).
7. Logo and app icon: chosen (व katori, section 6.1). Still open:
   - a professional trademark search;
   - whether the wordmark keeps "AI";
   - matching pen and pen deep against a physical Pantone guide before anything is printed.
8. Caregiver alerts at night: should Skip today alerts wait for the caregiver's quiet hours (current default), or break through like urgent help?
9. Family sharing and plans: when Kamla is on Free and Priya pays for Plus, does Priya's plan cover sharing (the boards assume yes)?
10. Allow pixlpin.com in the environment's network settings if you want its references reviewed in the next pass.
