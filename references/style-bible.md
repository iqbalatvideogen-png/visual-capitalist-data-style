# Data motion style bible (full)

## 1. Palette

| Role | Hex |
| --- | --- |
| Background | `#F4F1EA` |
| Ink | `#121212` |
| Muted | `#6B6B6B` |
| Grid | ink 12 % |
| Highlight | `#E4572E` |
| Categorical 1–10 | `#2F6DB5` `#E4572E` `#F3A712` `#29A36A` `#8E5BB5` `#1BA3B8` `#D1477A` `#6B7A8F` `#B5651D` `#4C9F70` |
| Sequential (low→high) | `#F1E7D3` `#E9C38A` `#D88A4A` `#B34E2C` `#6E2A1E` |
| Diverging | `#2F6DB5` … `#F4F1EA` … `#E4572E` |

Check categorical colours for colour-blind safety (simulate deuteranopia) and add direct labels so colour is never the only key.

## 2. Type scale

| Element | 16:9 | 9:16 |
| --- | --- | --- |
| Title | 60 px Inter 800 | 64 px |
| Subtitle | 30 px Inter 400 muted | 34 px |
| Bar label | 30–34 px Inter 700 | 30 px |
| Value | 30 px Inter 600 tabular | 30 px |
| Axis | 24 px Inter 500 muted | 24 px |
| Watermark year | 220 px Inter 800 at 18 % | 150 px |
| Big number (poster) | 200–360 px Inter 800 | 220–300 px |
| Source | 22 px Inter italic muted | 24 px |

## 3. Layout (template values)

- 16:9 race: plot top T 280, bottom B 850, label column right-aligned at plot left − 18 px, progress rail at B + 34, rail years at B + 72.
- 9:16 race: top 10 bars, year watermark in the top band at SAFE.t + 330.
- Sankey: horizontal in 16:9 (sources left, targets right), vertical in 9:16.
- Poster: big number left, waffle right (16:9); stacked (9:16).

## 4. Motion

| Element | Duration | Easing |
| --- | --- | --- |
| Bar grow (entry) | 0.6 s, stagger 0.05 s | ease-out cubic |
| Race per key | 0.3–0.5 s | ease in-out between keys |
| Axis max change | lag 0.5 s | ease-out |
| Gridline in/out | 0.4 s fade | linear |
| Sankey ribbon sweep | 2–3 s | ease in-out |
| Count-up | 0.8–1.5 s | ease-out |
| Waffle fill | 1.5 s, groups of 10 | linear |

## 5. Sound map

| Event | Cue | Gain |
| --- | --- | --- |
| Each key (year) | `data_tick` | 0.15–0.25 |
| Rank change for the highlight | `pop` | 0.3 |
| Transition | `whoosh` | 0.4 |
| Final value | `chime` | 0.5 |
| Pre-reveal | `riser` | 0.4 |

Bed: `finance_drive` for markets/economics, `editorial_pulse` for social topics; −9 dB under voice.

## 6. Narration

**News explainer** preset for data passages; **Fast explainer** for hooks. Read units every time a new metric appears. Round spoken numbers sensibly ("about 4.2 billion"), but show the precise value on screen with its unit.
