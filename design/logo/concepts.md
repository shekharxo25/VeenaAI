# Logo concepts: round 1

Overview: `sheets/round1-concepts.png`. Tests: `sheets/round1-tests.png`. Masters: `concepts/*.svg` (256 grid, one colour #17191A, no live text, evenodd counters).

## Longlist

Each concept is scored 1 to 5 on five criteria (idea clarity, distinction, simplicity, relevance, strength at 16 px), for a total out of 25. Rows 13 and 14 were added during the build, after rows 1 and 2 failed their render tests.

| # | Concept (one sentence) | Mark type | Score | Verdict |
|---|---|---|---|---|
| 1 | **Level:** a katori seen from the side, filled to a line that runs past its rim like a gauge mark. | Abstract | 21 → 12 | Dropped after the render: the line read as a pan handle (v1), and the separated tick read as a hyphen, "U-" (v2) |
| 2 | **Thali:** a steel thali from above holding katoris filled to different levels (the current draft app icon). | Pictorial | 17 → 9 | Dropped after the render: every layout read as a face, an eye or an Indian wall socket below 32 px (`sheets/iterations/thali-layouts.png`) |
| 3 | **व katori:** the letter व drawn as a katori hanging from the headline, filled to its level. | Letterform (Devanagari) | 23 | **Built: C (recommended)** |
| 4 | Resonator: the veena's bowl and neck as one stroke. | Pictorial | 12 | Dropped: musical; reads as a spoon or a magnifier |
| 5 | A plate with a ballpoint tick. | Pictorial | 10 | Dropped: the tick is a cliché and clashes with Go ahead |
| 6 | A katori whose steam lines are strings. | Pictorial | 13 | Dropped: steam is a food cliché |
| 7 | A Latin V whose fork is a bowl. | Letterform | 13 | Reworked as 14 |
| 8 | Two katoris balanced on a line. | Abstract | 11 | Dropped: scales cliché; implies weighing people |
| 9 | Three concentric arcs: rim, bowl, level. | Abstract | 12 | Dropped: generic target |
| 10 | Wordmark with a headline bar over "veena". | Wordmark | 15 | Dropped: drifts into faux-Devanagari restaurant lettering |
| 11 | A bowl outline underlined by a pen stroke. | Abstract | 16 | Merged into 1 |
| 12 | A bowl with one dot, the answer. | Abstract | 11 | Dropped: vague |
| 13 | **Kudam:** the veena's resonator is called the kudam, which also means a pot; ours is round, under a rim line, filled to a level. | Pictorial | 20 | **Built: A** |
| 14 | **V level:** a V whose inside is filled flat to a line instead of meeting in a point. | Letterform (Latin) | 17 | **Built: B** |

Excluded from every concept: the four verdict shapes, and verdict green, amber and red.

## What the iterations fixed

- **v1:** C used a bowl open to the headline. It read as **प (pa)**, not व. In व the loop has its own top stroke, sitting below the headline (checked against Anek Devanagari, `sheets/iterations/v2.png`). From v2 the loop's rim sits 18 units under the headline.
- **v2:** A's gauge tick read as a cup handle and then as a hyphen. A became Kudam: a round pot filled to just below its widest point, with the rim bar standing in for "your line".
- **v3:** C's bowl was made rounder (ry 134 → 124) so it reads as a katori, not a cone. B was added as the Latin counterpart.
- **v4:** each mark was centred optically, using its ink centroid, not its bounding box:
  - A moved up 6 units because it is bottom-heavy.
  - B's arms were thickened to 36. Its level was raised to 122 so the flat notch still shows at 32 px.

## Round-1 test results (v4)

| Test | A Kudam | B V level | C व katori |
|---|---|---|---|
| 16 px | Holds: reads as a half-filled pot | Holds as a V; the level is lost | Readable; the headline gap closes to about 1 px, so it needs a small-size cut |
| 32 px | Clear | Notch just visible | Clear; the letter reads |
| One colour / reversed / on pen | Pass | Pass | Pass |
| Squint (blur) | Pot and fill survive | V survives | Headline plus heavy bowl survive |
| Mirror / 180° | Symmetric / reads as a helmet (harmless) | Symmetric / reads as Λ (harmless) | Reads as a mirrored letter / a bell on a bar (harmless) |
| Letter test | n/a | V at first glance | व at first glance (to Hindi readers) |
| Shelf (vs leaf, apple, heart-pulse, plate-and-fork, ring) | Distinct, though round like the plate and ring signs | Distinct from the category, but generic among V marks | Most distinct |
| App icon, 29–120 pt | Strong | Strong, but plain | Strong and ownable |

Not run: the peer test against the skill's logo library, because the library is not installed here. Category stand-ins were drawn locally instead (generic, not real logos).

## Rebuilding

`tools/concepts.py <version>` writes the SVGs. Before running it, put AnekLatin.ttf and AnekDevanagari.ttf (both OFL, from Google Fonts) in `design/fonts/`; `tools/wordmark.py` looks for them there.

Other scripts:
- `render.js` renders SVG to PNG;
- `testsheet.py` and `conceptsheet.py` write the HTML sheets;
- `shot.js` screenshots those sheets.

All of them need Playwright with Chromium, plus `uharfbuzz` and `fontTools`.
