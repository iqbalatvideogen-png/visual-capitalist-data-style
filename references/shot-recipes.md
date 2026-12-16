# Shot recipes (data motion)

## D1 Race (9–20 s)
- 0.0 title and subtitle (metric, top N, unit). 0.3 bars grow from zero, staggered.
- Race runs 0.3–0.5 s per key with smoothed ranks, year watermark, progress rail. `data_tick` per key.
- Pause 1 s on one key event with a leader annotation. Final values hold 2 s; `chime`.

## D2 Line reveal (5 s)
- Axis and zero line first (0.4 s). Line draws over 3 s with a dot at the head and the value tag following.
- Event markers (dashed vertical + tag) appear as the head passes.

## D3 Sankey (5 s)
- Title; source nodes appear (0.4 s), ribbons sweep (2.4 s), target nodes and labels (value · %) fade in. Hold 1.5 s.

## D4 Waffle poster (4 s)
- Big number counts up (1.2 s) on the left; 10×10 waffle fills by tens on the right; legend "1 square = 1 %".

## D5 Per-capita flip (5 s)
- Totals bars shown; then "per person" tag stamps in and the bars re-sort and rescale (1.2 s). Highlight the series whose rank changes most.

## D6 Real vs nominal (5 s)
- Nominal line (grey) draws; real line (highlight) draws on top; label both; base year in the subtitle.

## D7 Compounding (6 s)
- Linear axis; curve draws; then axis morphs to log over 1.2 s with a "log scale" stamp; the curve straightens.

## D8 Basket shrink (5 s)
- Row of item icons sized by purchasing power; the year counter advances; items shrink proportionally; the price index value at right.

## D9 Slope chart (4 s)
- Two vertical axes (year A, year B); lines extend left to right; highlight one; labels at both ends.

## D10 Big-number hook for Shorts (2–3 s)
- One number 260–360 px, unit under it, source line, `sub_drop` or `chime`. Cut on the next word.
