---
name: visual-capitalist-data-style
description: >-
  Produces honest animated data stories: bar chart races, line reveals, Sankey flows, waffle grids,
  compounding curves, shrinking baskets and big-number posters with labelled sources and zero
  baselines. Covers data sourcing (World Bank, Our World in Data, FRED and others with licences),
  honest-chart rules (baselines, per-capita vs total, inflation adjustment, uncertainty), rank-swap
  smoothing for races, Sankey layout, kinetic number typography, shot recipes, sound and narration,
  a CSV to race-keyframe JSON script and a runnable Canvas2D template in 16:9 and 9:16. Use when the
  user says "bar chart race", "data visualization video", "animated chart", "Sankey diagram video",
  "data journalism", "visualize this dataset", "Polymatter-style economics chart", "stat race" or wants
  numbers to carry the story.
---

# Data Journalism Motion

Turn a dataset into a short, honest, animated argument. Charts move only to show change; every number has a source on screen; the viewer can tell totals from rates and nominal from real. The skill covers sourcing, preparing data, choosing the chart, and rendering deterministic Canvas2D scenes in 16:9 and 9:16.

## When to use

- Rankings over time (bar chart races), shares and flows (Sankey, waffle), growth and compounding, prices and inflation, cycles.
- Explainer segments in other styles that need a correct chart (Vox-style, noir corporate sagas, news).
- Shorts built around one surprising number.

## When not to use

- The story is mainly about places: use `johnny-harris-style`.
- Mathematical proofs and functions: use `3blue1brown-style` or `manim-animation-engine`.
- 3D bar cities as spectacle: use `scale-comparison-3d-style`.
- Editorial collage with occasional charts: use `vox-style` (it borrows this skill's chart rules).

## Inputs

Read `brief.md`, `research/ledger.md`, `research/sources.md`, `script/script.md`, `storyboard/shots.json`. If missing, ask once:

1. The claim the data should test, in one sentence.
2. Dataset(s): link or file, licence, version/date, units.
3. Total or per-capita? Nominal or inflation-adjusted? Which base year?
4. Length, aspects, variation.
5. Entities to highlight (one story series).

## Workflow

1. **Data ledger.** For each dataset record source, URL, licence, download date, units, coverage, known breaks in `research/sources.md`; put the claim and the computed numbers in `research/ledger.md`. **Gate:** user approves the claim and the metric (total vs per capita, nominal vs real).
2. **Prepare.** Clean in a notebook or script; keep raw files untouched in `research/data/raw/`. For a race run `python3 scripts/csv_to_race.py data.csv --title "..." --unit "..." --source "..." --top 12 -o scenes/data/race.json`; paste the JSON into the template's `<script id="race-data">` tag.
3. **Chart choice.** Use the table in `references/honest-charts.md` (ranking → race or slope; parts of whole → waffle or stacked bar; flows → Sankey; change → line). **Gate:** user approves chart types per beat.
4. **Animated sample (10–20 s).** Adapt `templates/scene.html` (race → Sankey → waffle poster). Render both aspects with `deterministic-canvas-engine/scripts/render_scene.py`. **Gate:** motion, readability and sound approved; record in `brief.md` `## Decisions`.
5. **Shot list** with `references/shot-recipes.md`; each chart shot lists dataset, metric and source line.
6. **First full scene.** **Gate.**
7. **Full production**, readcheck, number check against the ledger (every on-screen number), `events` to `sound-design-mix`, `video-assembly-render`, `video-quality-review`.

## Style bible

More in `references/style-bible.md`; honesty rules in `references/honest-charts.md`.

### Palette (default "Paper Data")

| Role | Hex | Use |
| --- | --- | --- |
| Background | `#F4F1EA` | Warm paper ground |
| Ink | `#121212` | Titles, values, baseline |
| Muted | `#6B6B6B` | Axis labels, subtitles, source |
| Grid | `#121212` at 12 % | Gridlines |
| Highlight | `#E4572E` | The story series, progress rail |
| Categorical | `#2F6DB5 #E4572E #F3A712 #29A36A #8E5BB5 #1BA3B8 #D1477A #6B7A8F #B5651D #4C9F70` | Up to 10 series; grey the rest |

Rules: one highlighted series per shot; others desaturated to 35–60 % or grey. Colour encodes identity and keeps it across all shots.

### Typography

- `Inter` 800 for titles (56–64 px), 400 for subtitles (30–34 px), 600–700 for labels (26–34 px).
- Numbers: `Inter` with `font-variant-numeric: tabular-nums` (or `Roboto Mono`); values right of bars.
- Year/period watermark: Inter 800, 150–220 px, 18–25 % ink.
- Source line: Inter italic 20–24 px, bottom left, always visible.

### Texture

Paper grain overlay 4–6 % from seeded tiles; no gradients on bars except a 12 % top sheen. Data stays crisp: never blur or distort the marks.

### Chart grammar

- Bars start at zero; the zero line is 3–4 px ink.
- Gridlines from a nice-step function (1, 2, 2.5, 5 × 10^n) that fade in and out as the scale changes.
- Race: values interpolate with ease-in-out between keys; ranks are smoothed by averaging rank over ±0.25 s (a pure function of t), so bars glide rather than teleport; bars beyond top N fade before their slot.
- Sankey: node heights proportional to totals; ribbons as cubic Bézier bands; reveal by sweeping a clip; labels show value and share.
- Waffle: 10×10 grid with "1 square = 1 %" legend.
- Annotations: short ink leader + 1–5 words on the point the narration names.

### Camera grammar

Mostly static frames; motion comes from data. Allowed: 2–4 % push during holds, slide transitions between charts (0.5 s), zoom into a single bar or node (1.5–2.5×) for the payoff.

### Timing

- Race: 0.3–0.5 s per key (year); total 8–20 s; pause 1 s on key events with an annotation.
- Line draw: 2–4 s; Sankey reveal: 2–3 s; number count-up: 0.8–1.5 s with ease-out.
- Hold every finished chart ≥ 2 s before moving on.

### Sound palette

Bed `finance_drive` or `editorial_pulse`, −9 dB under voice. Spot: soft `data_tick` per key (gain 0.15–0.25, every key or every other), `whoosh` on transitions, `chime` on the final value, `riser` before a reveal, `pop` on waffle squares (grouped).

### Narration

Plain, precise, with units spoken ("per person, in 2015 dollars"). Use the **News explainer** preset in `voiceover-direction` for most data passages and **Fast explainer** for the hook. Never say "skyrocketed" unless the chart shows it on an honest scale.

### Dual aspect

16:9: chart in the right 75 %, labels left of bars. 9:16: chart full width, top 10 bars, title and subtitle above y 400, year watermark in the top band, Sankey vertical (sources top, targets bottom).

## Variations

1. **Paper Data** (default): palette above.
2. **Night Terminal**: `#0E1116` ground, `#E6EDF3` ink, highlight `#3FB950`, losses `#F85149`. For markets and tech.
3. **Policy Mono**: ink-only charts with a single `#2F6DB5` highlight; for serious topics where colour would trivialise.
4. **Kinetic Poster**: big numbers (200–360 px) with short words, waffle and stat blocks, 1–2 s cuts. For Shorts and hooks.
5. **3D Columns**: extruded bars on a map or grid via Three.js for one payoff shot (keep the zero plane and a source line); hand off to `scale-comparison-3d-style` for heavy 3D.

## Quality checklist

- [ ] Every number on screen matches `research/ledger.md` and its dataset version.
- [ ] Source line on every chart frame, with dataset name and year.
- [ ] Bar and area charts start at zero; log scales are labelled "log scale".
- [ ] Totals vs per capita stated in the title or subtitle; money says nominal or real (base year).
- [ ] Gaps filled only by interpolation, never extrapolated; interpolation disclosed if material.
- [ ] Colour is consistent per entity across shots; one highlight per shot.
- [ ] Race bars never teleport (watch frames around rank swaps).
- [ ] Text in safe areas; readcheck passes; both aspects at 3+ timestamps.
- [ ] Licences in `review/credits.md` (World Bank CC BY 4.0, OWID CC BY, FRED per-series terms).

## Common mistakes

- Racing totals for countries of very different sizes when the claim is about people's lives (use per capita).
- Nominal money over decades. Adjust for inflation and say so.
- Smooth curves through sparse data that invent peaks. Interpolate linearly; mark real data points.
- Too many series. Top 8–12, the rest as "other".
- Chart junk: 3D, shadows, gradients on bars.

## Troubleshooting

| Symptom | Fix |
| --- | --- |
| Bars jitter during swaps | Increase rank-averaging window (NS samples) or lengthen time per key. |
| Labels overlap in 9:16 | Show top 10 only; shorten names; move value labels inside long bars. |
| Axis jumps | Animate the max with an eased lag (0.5 s) and fade gridlines by step. |
| Sankey ribbons cross messily | Order targets by the weighted mean position of their sources. |
| CSV has "..", commas or footnotes | `csv_to_race.py` ignores "..", "NA" and thousand separators; remove footnote rows first. |

## Works with

- Receives from: `deep-topic-research`, `source-verification`, `story-architecture`, `retention-scriptwriting`.
- Uses: `deterministic-canvas-engine`, `kinetic-typography-style` (number posters), `voiceover-direction`.
- Hands off to: `sound-design-mix`, `video-assembly-render`, `video-quality-review`.
- Alternatives and partners: `vox-style`, `lemmino-noir-style` (corporate charts), `scale-comparison-3d-style`, `global-news-playbook`.

References: `references/honest-charts.md` (rules, data sources and licences, per-capita, inflation), `references/style-bible.md`, `references/shot-recipes.md`, `scripts/csv_to_race.py` (CSV → race JSON, `--help`), `templates/scene.html` (18 s: race, Sankey, waffle), `examples/energy-race-request.md`.
