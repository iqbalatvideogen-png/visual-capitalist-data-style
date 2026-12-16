# Worked example: electricity generation race

Hypothetical plan; no numbers are claimed here. All values come from the downloaded dataset at build time.

## Request

> "Make a bar chart race of which countries generate the most solar electricity since 2000, then show where it is used. 90 seconds, both 16:9 and a Short."

## Decisions (brief.md)

- Metric 1 (race): total solar generation (TWh) per country, because the question is "who generates the most". A follow-up shot flips to per-capita (kWh per person) because the narration asks "and per person?".
- Data: Our World in Data energy dataset (CC BY 4.0; underlying sources cited in its codebook) downloaded on the build date; population from the same file.
- Flows (Sankey): only if a sourced end-use breakdown exists for one country; otherwise drop the beat.
- Variation: Paper Data. Voice preset: News explainer, hook in Fast explainer.

## Commands

```bash
# wide CSV prepared from the OWID file: country,2000,...,2023 for solar TWh
python3 scripts/csv_to_race.py research/data/solar_twh_wide.csv \
  --title "Solar electricity generation" --unit "TWh" --entity "countries" \
  --source "Our World in Data, energy dataset (downloaded YYYY-MM-DD)" --top 12 \
  -o scenes/data/race.json
# per-capita version for the flip shot (D5)
python3 scripts/csv_to_race.py research/data/solar_twh_wide.csv --per-capita research/data/pop_wide.csv \
  --scale 1e9 --unit "kWh per person" --entity "countries" --source "OWID energy dataset; population: OWID" \
  --top 12 -o scenes/data/race_pc.json
```

(TWh to kWh is ×1e9; dividing by people gives kWh per person.)

## Shot list extract

```json
[
  {"id": "S01", "beat": "B01", "start": 0, "end": 3, "visual": "big number hook (D10) from verified ledger value", "camera": "static", "text_on_screen": "[value] TWh", "sfx": "chime", "style_skill": "visual-capitalist-data-style"},
  {"id": "S02", "beat": "B02", "start": 3, "end": 18, "visual": "race 2000-2023 top 12 (D1)", "camera": "static", "text_on_screen": "Solar electricity generation, TWh", "sfx": "data_tick per year", "style_skill": "visual-capitalist-data-style"},
  {"id": "S03", "beat": "B03", "start": 18, "end": 23, "visual": "per-capita flip (D5)", "camera": "static", "text_on_screen": "per person", "sfx": "whoosh", "style_skill": "visual-capitalist-data-style"}
]
```

## QA notes

Check three values by hand against the raw file; confirm the race end year matches the dataset's latest complete year; confirm the source line names the download date.
