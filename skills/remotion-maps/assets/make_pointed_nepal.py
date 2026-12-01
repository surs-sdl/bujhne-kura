#!/usr/bin/env python3
"""make_pointed_nepal.py — build the canonical pointed-Nepal geometry.

Source: Acesmndr/nepal-geojson districts file (77 districts). The union of
all districts is Nepal's outline WITH the pointed NW tip
(Kalapani-Lipulekh-Limpiyadhura / चुच्चे नक्सा): Darchula reaches
(80.607E, 30.471N); country bbox lon 80.051-88.205, lat 26.348-30.471.

Natural Earth files (nepal_8_splh.json, asia_9_jus2.json, world_10_nnfu.json)
show the PRE-2020 border (westmost point ~80.716E at lat > 30) — they must
NEVER be used for Nepal's outline. This file is the single source of truth
for Nepal's shape in every map (Nepal, Asia, world).

Usage:
  python3 make_pointed_nepal.py --districts <nepal-with-districts-acesmndr.geojson> \
      --out nepal-pointed.geojson
"""
import argparse, json
from shapely.geometry import shape, mapping
from shapely.ops import unary_union
from shapely import make_valid

ap = argparse.ArgumentParser()
ap.add_argument("--districts", required=True)
ap.add_argument("--out", required=True)
args = ap.parse_args()

data = json.load(open(args.districts))
# District polygons have tiny invalidities at shared borders (TopologyException
# on a raw union), so clean each one first; buffer(0) is sub-metre at this scale.
geoms = [make_valid(shape(f["geometry"])).buffer(0) for f in data["features"]]
print(f"districts: {len(geoms)}")
nepal = unary_union(geoms)
print(f"union type: {nepal.geom_type}")
minx, miny, maxx, maxy = nepal.bounds
print(f"bbox lon {minx:.3f}-{maxx:.3f}  lat {miny:.3f}-{maxy:.3f}")
# pointed-tip check: at lat > 30.0, how far west does Nepal reach?
tip = [c for poly in (list(nepal.geoms) if nepal.geom_type == "MultiPolygon" else [nepal])
       for ring in [poly.exterior] + list(poly.interiors)
       for c in ring.coords if c[1] > 30.0]
print(f"westmost point above lat 30: {min(tip, key=lambda c: c[0])} "
      f"(claimed Limpiyadhura ~80.06E, 30.42N)")

out = {
    "type": "FeatureCollection",
    "name": "nepal-pointed",
    "features": [{
        "type": "Feature",
        "properties": {
            "name": "Nepal",
            "name_ne": "नेपाल",
            "iso_a3": "NPL",
            "source": "Acesmndr/nepal-geojson (nepal-with-districts-acesmndr.geojson), union of 77 districts",
            "note": "Pointed NW tip (Kalapani-Lipulekh-Limpiyadhura, चुच्चे नक्सा). Canonical Nepal outline — use in every map.",
        },
        "geometry": mapping(nepal),
    }],
}
json.dump(out, open(args.out, "w"), ensure_ascii=False)
print(f"wrote {args.out}")
