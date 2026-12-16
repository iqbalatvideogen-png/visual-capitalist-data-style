# Honest charts and data sourcing

## 1. Rules

1. **Zero baselines** for bars, columns and areas. Lines may use a non-zero axis if the axis is labelled and the change is not exaggerated by the framing; prefer showing zero when the story is about magnitude.
2. **Label the source** on every chart frame: dataset, publisher, year/version. Put the full citation in `research/sources.md` and the credits.
3. **Total vs per capita.** Totals answer "how much in all"; per capita answers "how much per person". Country comparisons of welfare, emissions per person, income: per capita. Global share, market size, supply: totals. Say which in the subtitle.
4. **Nominal vs real.** Money over time must be inflation-adjusted (CPI or deflator, base year stated) unless the story is explicitly about nominal values. Cross-country money: PPP when comparing living standards; market exchange rates when comparing purchasing on world markets.
5. **Rates vs counts.** Use rates (per 100k) for crime, disease, accidents across different populations.
6. **Breaks and gaps.** Mark series breaks (method changes) with a dashed segment or footnote. Interpolate gaps linearly at most; never extrapolate; disclose.
7. **Uncertainty.** Show ranges (band or whiskers) when the source gives them; say "estimate" in narration.
8. **Log scales** only when the audience is told; label "log scale" on the axis.
9. **Cherry-picking.** Show a start year that is not chosen to exaggerate; if a different window changes the conclusion, say so.
10. **Colour honesty.** Sequential palettes for ordered data, diverging only around a meaningful midpoint, categorical for identity.

## 2. Chart chooser

| Question | Chart | Animation |
| --- | --- | --- |
| Who leads over time? | Bar chart race, bump chart | interpolated race, smoothed ranks |
| How did one thing change? | Line | draw-on with moving head |
| Parts of a whole now | Waffle, stacked bar | squares fill in groups |
| Where does it go? | Sankey | ribbon sweep |
| Two moments compared | Slope chart, dumbbell | lines extend from left to right |
| How big vs another? | Bars, scaled squares | grow from zero |
| Compounding | Line on linear axis, then log | draw-on, then axis morph with label |
| Prices of a basket | Shrinking items / bars indexed to 100 | items scale down with value |
| Cycles | Circular clock or phase plot | hand rotates, phases light |

## 3. Data sources and licences

| Source | Content | Licence | Access |
| --- | --- | --- | --- |
| World Bank Open Data (WDI) | Development indicators by country/year | CC BY 4.0 | data.worldbank.org, API `api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.KD?format=json` |
| Our World in Data | Curated series with sources | CC BY 4.0 for OWID charts/data (check underlying source terms) | ourworldindata.org; each chart has CSV download, `.../grapher/<slug>.csv` |
| FRED (St. Louis Fed) | US and international macro series | Public data, but some series are copyrighted by third parties; check each series' notes | fred.stlouisfed.org, CSV per series `fredgraph.csv?id=CPIAUCSL` |
| IMF WEO / IFS | Macro forecasts and stats | IMF terms (free reuse with attribution, check) | imf.org/en/Publications/WEO |
| OECD Data Explorer | OECD country indicators | CC BY 4.0 (most) | data-explorer.oecd.org |
| Eurostat | EU statistics | Free reuse with attribution | ec.europa.eu/eurostat |
| UN Data / UN DESA population | Population, prospects | Varies (generally free with attribution) | population.un.org |
| National statistics offices | Detailed national series | Usually open government licences | per country |

Always store the raw download with its date. Note the indicator code in the source line ("World Bank WDI, NY.GDP.PCAP.KD, 2024").

## 4. Per-capita workflow

1. Totals CSV (wide, same entity names) and population CSV from the same year range.
2. `python3 scripts/csv_to_race.py totals.csv --per-capita pop.csv --scale 1 --unit "kg per person" --source "Source A; population: UN WPP 2024" -o race.json`.
3. Check one value by hand and log it in `research/ledger.md`.

## 5. Inflation adjustment

real = nominal × CPI(base) / CPI(year). Use the same CPI series for every value; say "in 2024 dollars". For multi-country money, convert with PPP factors from the World Bank (`PA.NUS.PPP`).

## 6. Rank-swap smoothing (bar races)

Rank at time t = mean over k of rank(values(t + (k − n/2)·Δ)), with n ≈ 14 and Δ ≈ 0.035 s. Because values are a pure function of t, the smoothed rank is too, so frames stay deterministic. Bars below the top N fade from rank N − 0.35 to N + 0.3 so they never pass under the axis rail.

## 7. Sankey layout

Node size = sum of links; nodes stacked with a fixed gap; scale = (span − gaps) / total. Each link occupies a running offset in its source and target nodes. Draw ribbons as cubic Bézier bands with control points at 50 % of the distance. Order targets to minimise crossings (by weighted average of source positions).
