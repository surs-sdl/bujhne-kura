#!/usr/bin/env python3
"""swap_nepal.py — replace Nepal's geometry in ANY GeoJSON with the canonical
pointed outline (nepal-pointed.geojson), preserving the original feature's
properties (name, iso_a3, population, GDP, ...).

Matching: properties iso_a3 == 'NPL', or name/ADMIN in {'Nepal', 'NPL'}
(case-insensitive). Fails loudly if no Nepal feature is found — a map
without Nepal swapped is a map with the wrong border.

Usage:
  python3 swap_nepal.py --in world_10_nnfu.json --pointed nepal-pointed.geojson \
      --out world_10_nnfu-pointed.json
"""
import argparse, json
from shapely.geometry import shape, mapping

ap = argparse.ArgumentParser()
ap.add_argument("--in", dest="inp", required=True)
ap.add_argument("--pointed", required=True)
ap.add_argument("--out", required=True)
args = ap.parse_args()

pointed = json.load(open(args.pointed))["features"][0]["geometry"]
data = json.load(open(args.inp))
feats = data["features"] if isinstance(data, dict) else data

def is_nepal(f):
    p = f.get("properties", {}) or {}
    vals = [str(p.get(k, "")).strip().lower()
            for k in ("iso_a3", "name", "NAME", "ADMIN", "admin", "NAME_EN")]
    return "npl" in vals or "nepal" in vals

swapped = 0
for f in feats:
    if is_nepal(f):
        old = shape(f["geometry"])
        f["geometry"] = pointed
        swapped += 1
        print(f"swapped '{f.get('properties', {}).get('name')}' "
              f"bbox {tuple(round(v, 3) for v in old.bounds)} -> "
              f"{tuple(round(v, 3) for v in shape(pointed).bounds)}")
if swapped == 0:
    raise SystemExit("ERROR: no Nepal feature found in " + args.inp)
print(f"swapped {swapped} Nepal feature(s); total features {len(feats)}")
json.dump(data, open(args.out, "w"), ensure_ascii=False)
print(f"wrote {args.out}")
