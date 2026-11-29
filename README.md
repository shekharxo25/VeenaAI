# VeenaAI

The food tracker for people with more than one chronic illness. Before you eat, it checks the meal against every condition and medicine you have and gives one answer: Go ahead, Have less, Skip today, or Ask first.

This repository holds the product design (stage 1 of the master prompt): the spec, design tokens, Xcode colour assets, every screen as a buildable board, and the logo kit. The PRD (stage 2) and the native iOS app (stage 3) come next. The design was started in the BaraSteps repository and moved here with its history.

| Path | What it is |
|---|---|
| `DESIGN.md` | The design spec and source of truth: direction, tokens with a WCAG contrast record, type, components, motion, accessibility, copy and Hindi, the onboarding worksheet (FLOW), permissions and notifications (NOTIFY), Rhythm (STREAK), specs for all 50 screens, widgets, the anti-slop checklist and the open decisions (section 20) |
| `design/Colors.xcassets` | Xcode colour assets for the `DesignSystem` package: 28 colours, each with light, dark and Increase Contrast variants |
| `design/tokens.json` | The same tokens plus spacing, radii, type and motion, in W3C design-token format |
| `design/boards/sheets/` | Contact sheets of every board, light and dark: the quickest way to see the whole design |
| `design/boards/STORY-REHEARSAL.md` | The Story boards: the core loop as an 11-second scene on the canvas's Story page, how it was filmed, and what was not checked |
| `design/boards/project/` | The 83 built boards (`.dc.html`), the shared stylesheet `veena.css` and the canvas index |
| `design/boards/src/` | Board sources (`<board>.body.html`) |
| `design/boards/tools/` | The generators and build scripts (plate, verdict glyphs, ghost portion, Rhythm row, app icon and logo from the kit, stylesheet, renderer) |
| `design/boards/BOARD-BRIEF.md` | The brief and shared sample data the boards were built from |
| `design/logo/` | The logo: brief, concepts, the full kit (SVG masters, PNGs, Xcode AppIcon set, Icon Composer layers, web icons, usage guide PDF, presentation board) and the scripts that build it. Start with `design/logo/README.md` |
| `design/boards/renders/` | Every board rendered at 1x in light and dark (166 PNGs): reference images for the Swift build |
| `design/boards/project/assets/` | The storyboard frames the capture board loads as uploaded images, with an id-to-frame manifest |
| `design/fonts/` | Anek Latin and Anek Devanagari (variable TTFs) with their SIL Open Font License texts; the logo tools use them |
| `design/archive/` | Earlier VeenaAI designs from before DESIGN.md v2, exported from claude.ai with their images: the first design system and its web page, iOS app v1 and v2, and the 45-screen prototype. See `design/archive/README.md` |
| `docs/inputs/` | What the design was built from: the iOS master prompt, the FLOW, NOTIFY and STREAK briefs, the capture-transition reference video, and the two design skills used |
| `docs/business/` | Business plan and investor concept document (Markdown and Word), and the pre-seed page. See `docs/README.md` |
| `docs/research/` | Working analysis behind design decisions (the capture-transition frame study) |

The interactive canvas (every board, press Play to click through) is at https://claude.ai/artifact/K3krDL6CwEvYGpfB3kBX3e. It is private until shared from its Share menu.

All nutrient values, lab values, limits and medicine rules in the boards are illustrative sample data, not clinical fact.

## Rebuilding the boards

From `design/boards/`:

```bash
python3 tools/build_css.py project/veena.css
```

```bash
python3 tools/mk.py src/*.body.html project
```

```bash
node tools/render.js shots both 2 project/today.dc.html
```

`render.js` needs Playwright with Chromium. `gen.py` documents the plate, glyph, ghost, rhythm and app-icon generators at the top of the file.
