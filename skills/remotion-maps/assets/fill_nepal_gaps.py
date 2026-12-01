#!/usr/bin/env python3
"""fill_nepal_gaps.py — close the slivers left after the pointed swap.

The pointed outline (acesmndr union) and the Natural Earth outline differ in
BOTH directions: pointed sticks out at the NW tip, but along some stretches
(Mahakali river, northern ridge) the old NE border sticks out a little
further — different digitisation of the same border. After swap + clip,
those stretches are white gaps: neither Nepal nor any neighbour covers them.

Fix: Nepal's final geometry = union(pointed Nepal, old Nepal from the
original file). The tip is preserved (union keeps the outer envelope), the
gaps close, and neighbours still cannot overlap — old Nepal never overlapped
old India/China, and the neighbours were already clipped by the pointed
outline.

Usage:
  python3 fill_nepal_gaps.py --in world_10_nnfu-pointed.json \
      --orig ~/workspace/user/files/world_10_nnfu.json \
      --pointed nepal-pointed.geojson
"""
import argparse, json
from shapely.geometry import shape, mapping
from shapely import make_valid
from shapely.ops import unary_union
from pyproj import Geod

GEOD = Geod(ellps="WGS84")

ap = argparse.ArgumentParser()
ap.add_argument("--in", dest="inp", required=True)
ap.add_argument("--orig", required=True)
ap.add_argument("--pointed", required=True)
args = ap.parse_args()

def area_km2(g):
    return abs(GEOD.geometry_area_perimeter(g)[0]) / 1e6

def find_nepal(d):
    for f in d["features"]:
        p = f.get("properties", {}) or {}
        if str(p.get("iso_a3", "")).lower() == "npl" or str(p.get("name", "")).lower() == "nepal":
            return f
    raise SystemExit("no Nepal feature found")

pointed = shape(json.load(open(args.pointed))["features"][0]["geometry"])
data = json.load(open(args.inp))
orig = json.load(open(args.orig))
old_np = shape(find_nepal(orig)["geometry"])
cur_np = shape(find_nepal(data)["geometry"])

print(f"pointed-only area: {area_km2(pointed):,.1f} km²")
print(f"old NE area:       {area_km2(old_np):,.1f} km²")
print(f"pointed beyond old: {area_km2(pointed.difference(old_np)):,.1f} km² "
      f"(the claimed tip area)")
print(f"old beyond pointed: {area_km2(old_np.difference(pointed)):,.1f} km² "
      f"(digitisation slivers -> filled)")

final = make_valid(unary_union([pointed, old_np])).buffer(0)
f = find_nepal(data)
f["geometry"] = mapping(final)
print(f"final Nepal area:  {area_km2(final):,.1f} km², bbox "
      f"{tuple(round(v, 3) for v in final.bounds)}")

# verify: no neighbour overlaps final Nepal, and old Nepal is fully covered
for feat in data["features"]:
    p = feat.get("properties", {}) or {}
    if str(p.get("iso_a3", "")).lower() == "npl":
        continue
    g = shape(feat["geometry"])
    if g.intersects(final):
        ov = area_km2(g.intersection(final))
        if ov > 1e-6:
            print(f"WARNING: {p.get('name')} still overlaps final Nepal by {ov:.2f} km²")
print("gap check: old Nepal minus final Nepal = "
      f"{area_km2(old_np.difference(final)):.6f} km² (must be 0)")

json.dump(data, open(args.inp, "w"), ensure_ascii=False)
print(f"wrote {args.inp}")
