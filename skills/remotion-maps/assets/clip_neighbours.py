#!/usr/bin/env python3
"""clip_neighbours.py — remove the old-border overlap in the Nepal section.

After swap_nepal.py puts the pointed Nepal outline into a file, the
neighbours (India, China) still carry the OLD border: their polygons overlap
the claimed Kalapani-Lipulekh-Limpiyadhura triangle. This script subtracts
the pointed Nepal polygon from every other feature that intersects it, so
Nepal's border becomes the shared border — no overlaps, no gaps.

Usage:
  python3 clip_neighbours.py --in world_10_nnfu-pointed.json \
      --pointed nepal-pointed.geojson [--out same-file-by-default]

With no --out, the input file is overwritten in place (originals in
~/workspace/user/files/ are never touched). Prints per-country removed area
(geodesic km²) and a final overlap check (must be 0).
"""
import argparse, json
from shapely.geometry import shape, mapping
from shapely import make_valid
from pyproj import Geod

GEOD = Geod(ellps="WGS84")

ap = argparse.ArgumentParser()
ap.add_argument("--in", dest="inp", required=True)
ap.add_argument("--pointed", required=True)
ap.add_argument("--out", default=None)
args = ap.parse_args()

nepal_geom = shape(json.load(open(args.pointed))["features"][0]["geometry"])
data = json.load(open(args.inp))
feats = data["features"] if isinstance(data, dict) else data

def name_of(f):
    p = f.get("properties", {}) or {}
    return p.get("name") or p.get("NAME") or p.get("ADMIN") or "?"

def area_km2(g):
    return abs(GEOD.geometry_area_perimeter(g)[0]) / 1e6

for f in feats:
    p = f.get("properties", {}) or {}
    if str(p.get("iso_a3", "")).lower() == "npl" or str(p.get("name", "")).lower() == "nepal":
        continue
    g = make_valid(shape(f["geometry"]))
    if not g.intersects(nepal_geom):
        continue
    overlap = g.intersection(nepal_geom)
    removed = area_km2(overlap)
    cleaned = make_valid(g.difference(nepal_geom)).buffer(0)
    f["geometry"] = mapping(cleaned)
    print(f"clipped {name_of(f)}: removed overlap {removed:.1f} km²")

# final check: no feature may intersect Nepal anymore
bad = []
for f in feats:
    p = f.get("properties", {}) or {}
    if str(p.get("iso_a3", "")).lower() == "npl":
        continue
    g = shape(f["geometry"])
    if g.intersects(nepal_geom):
        ov = area_km2(g.intersection(nepal_geom))
        if ov > 1e-6:  # ignore floating-point slivers (< 1 m^2)
            bad.append((name_of(f), ov))
print("overlap check:", "CLEAN — no overlaps remain" if not bad else f"STILL OVERLAPPING: {bad}")

out = args.out or args.inp
json.dump(data, open(out, "w"), ensure_ascii=False)
print(f"wrote {out}")
