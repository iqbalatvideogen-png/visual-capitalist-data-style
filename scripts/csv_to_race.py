#!/usr/bin/env python3
"""Convert a CSV into the RACE keyframe JSON used by visual-capitalist-data-style/templates/scene.html.

Accepts two layouts:
  wide:  name,2000,2001,2002,...        (one row per entity, one column per year)
  long:  entity,year,value              (one row per observation; column names set with --cols)

Output shape:
  {"title", "unit", "source", "entity", "keys": [years], "series": [{"name", "values": [...]}, ...]}

Missing years are filled by linear interpolation between known values (never extrapolated: leading
and trailing gaps keep the nearest known value and are listed in a warning). Optionally divide by a
population CSV to produce per-capita values, and keep only the top-N entities by peak value.

Examples:
  python3 csv_to_race.py data.csv --title "Output by region" --unit "tonnes" --source "World Bank WDI, 2024" -o race.json
  python3 csv_to_race.py long.csv --layout long --cols country,year,value --top 12 -o race.json
  python3 csv_to_race.py totals.csv --per-capita pop.csv --scale 1000 --unit "kg per person" -o race.json
"""
import argparse
import csv
import json
import sys


def read_wide(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    if not rows:
        sys.exit("empty CSV")
    header = rows[0]
    years, cols = [], []
    for i, h in enumerate(header[1:], start=1):
        try:
            years.append(int(float(h)))
            cols.append(i)
        except ValueError:
            continue  # skip non-year columns such as "code"
    data = {}
    for r in rows[1:]:
        if not r or not r[0].strip():
            continue
        vals = {}
        for y, c in zip(years, cols):
            v = r[c].strip() if c < len(r) else ""
            if v not in ("", "..", "NA", "nan"):
                vals[y] = float(v.replace(",", ""))
        data[r[0].strip()] = vals
    return data


def read_long(path, cols):
    ent, yr, val = cols
    data = {}
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            v = (r.get(val) or "").strip()
            if v in ("", "..", "NA", "nan"):
                continue
            data.setdefault(r[ent].strip(), {})[int(float(r[yr]))] = float(v.replace(",", ""))
    return data


def fill(vals, keys, name, warnings):
    known = sorted(vals)
    if not known:
        return None
    out = []
    for y in keys:
        if y in vals:
            out.append(vals[y])
            continue
        lo = max((k for k in known if k < y), default=None)
        hi = min((k for k in known if k > y), default=None)
        if lo is not None and hi is not None:
            a = (y - lo) / (hi - lo)
            out.append(vals[lo] + a * (vals[hi] - vals[lo]))
        else:
            out.append(vals[lo if lo is not None else hi])
            warnings.append(f"{name}: {y} held at nearest known value (no extrapolation)")
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv")
    p.add_argument("-o", "--out", default="-", help="output JSON path (default stdout)")
    p.add_argument("--layout", choices=["wide", "long"], default="wide")
    p.add_argument("--cols", default="entity,year,value", help="long layout column names: entity,year,value")
    p.add_argument("--title", default="Untitled")
    p.add_argument("--unit", default="units")
    p.add_argument("--source", required=False, default="", help="source line shown on screen (required for publication)")
    p.add_argument("--entity", default="regions", help="plural noun for the entities, shown in the subtitle")
    p.add_argument("--from-year", type=int)
    p.add_argument("--to-year", type=int)
    p.add_argument("--top", type=int, default=0, help="keep the N entities with the highest peak value")
    p.add_argument("--per-capita", metavar="POP_CSV", help="wide CSV of population with the same entity names")
    p.add_argument("--scale", type=float, default=1.0, help="multiply values (e.g. 1000 for per-1000 people)")
    p.add_argument("--decimals", type=int, default=2)
    a = p.parse_args()

    data = read_long(a.csv, a.cols.split(",")) if a.layout == "long" else read_wide(a.csv)
    all_years = sorted({y for v in data.values() for y in v})
    if not all_years:
        sys.exit("no numeric year data found")
    y0 = a.from_year or all_years[0]
    y1 = a.to_year or all_years[-1]
    keys = list(range(y0, y1 + 1))
    warnings = []

    pop = read_wide(a.per_capita) if a.per_capita else None
    series = []
    for name, vals in data.items():
        vs = fill(vals, keys, name, warnings)
        if vs is None:
            continue
        if pop is not None:
            if name not in pop:
                warnings.append(f"{name}: no population row, dropped")
                continue
            ps = fill(pop[name], keys, name + " (pop)", warnings)
            vs = [v / q if q else 0.0 for v, q in zip(vs, ps)]
        vs = [round(v * a.scale, a.decimals) for v in vs]
        if any(v < 0 for v in vs):
            warnings.append(f"{name}: negative values; bar races need a zero baseline, consider another chart")
        series.append({"name": name, "values": vs})

    if a.top:
        series.sort(key=lambda s: max(s["values"]), reverse=True)
        series = series[: a.top]
    if not a.source:
        warnings.append("no --source given: the template shows the source line; add it before publishing")

    out = {"title": a.title, "unit": a.unit, "source": a.source, "entity": a.entity, "keys": keys, "series": series}
    text = json.dumps(out, indent=1, ensure_ascii=False)
    if a.out == "-":
        print(text)
    else:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"wrote {a.out}: {len(series)} series x {len(keys)} keys ({y0}-{y1})", file=sys.stderr)
    for w in warnings[:30]:
        print("warning:", w, file=sys.stderr)


if __name__ == "__main__":
    main()
