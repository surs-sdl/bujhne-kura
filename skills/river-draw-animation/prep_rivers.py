#!/usr/bin/env python3
"""prep_rivers.py — GeoJSON rivers -> rivers.json for the RiverDraw skill.

Usage:
  python3 prep_rivers.py --geojson nepal-rivers-8038.geojson \
      --rivers Sunkoshi,Tamor,Arun,Dudhkoshi,Likhu,Tamakoshi,Indrawati,Bhotekoshi \
      --main Sunkoshi --out rivers.json [--colors Sunkoshi:#38BDF8]

Reads name/name_ne from the GeoJSON, merges split segments upstream ->
downstream, projects to Web Mercator z12 pixels (same as the smallest-10
project, so paths align with district paths and satellite mosaics),
RDP-simplifies (4 px), computes confluences from geometry, and auto-assigns
a distinct colour per river (greedy, confluence neighbours never share).
Prints a report — READ IT: a missing river is a script error.
"""
import argparse, json, math, sys
from collections import defaultdict

PALETTE = ["#38BDF8", "#FBBF24", "#F472B6", "#34D399", "#A78BFA",
           "#FB923C", "#22D3EE", "#A3E635", "#FB7185", "#2DD4BF"]

Z = 12
WORLD = 256 * (2 ** Z)

def lonlat_to_px(lon, lat):
    x = (lon + 180) / 360 * WORLD
    y = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * WORLD
    return x, y

def norm(s):
    return (s or "").strip().lower().replace(" ", "").replace("-", "").replace("_", "")

# File names differ from the names scripts use. Add aliases here as they are found.
ALIASES = {
    "sunkoshi": "sunkosi",      # file: 'Sun Kosi' (सुन कोशी), 341.8 km, order 6
    "saptakoshi": None,         # NOT in nepal-rivers-8038: no Saptakoshi/Koshi main stem
    "sapta koshi": None,
}

def resolve_name(key, by_name, feats_len=None):
    """Requested normalised name -> (actual key in file or None, missing bool).

    Exact match first; then prefix match ('tamor' -> 'tamornadi'). If several
    file names share the prefix, take the one with the greatest total length
    (e.g. 'arun' -> 'arunriver' 164 km, not 'arunkhola' 54 km) and report it.
    """
    if key in by_name:
        return key, False
    alias = ALIASES.get(key, "MISS")
    if alias is None:
        return None, True   # known to be absent from this file
    if alias and alias in by_name:
        return alias, False
    cands = [k for k in by_name if k.startswith(key) or key.startswith(k)]
    if not cands:
        return None, True
    def total_len(k):
        return sum((f.get("properties", {}) or {}).get("length_km") or 0
                   for f in by_name[k])
    best = max(cands, key=total_len)
    print(f"  ~ {key} matched file name '{best}' (total {total_len(best)} km)")
    return best, False

def rdp(pts, tol):
    """Ramer-Douglas-Peucker on [(x,y), ...]."""
    if len(pts) <= 2:
        return pts
    def dist(p, a, b):
        ax, ay = a; bx, by = b; px, py = p
        dx, dy = bx - ax, by - ay
        L2 = dx * dx + dy * dy
        t = 0 if L2 == 0 else max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / L2))
        return math.hypot(px - (ax + t * dx), py - (ay + t * dy))
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        if j - i < 2:
            continue
        dmax, idx = 0, -1
        for k in range(i + 1, j):
            d = dist(pts[k], pts[i], pts[j])
            if d > dmax:
                dmax, idx = d, k
        if dmax > tol:
            keep[idx] = True
            stack += [(i, idx), (idx, j)]
    return [p for p, k in zip(pts, keep) if k]

def path_d(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)

def path_len(pts):
    return sum(math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
               for i in range(len(pts) - 1))

def seg_dist_deg(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--geojson", required=True)
    ap.add_argument("--rivers", required=True, help="comma-separated names")
    ap.add_argument("--main", default=None, help="main-stem river name")
    ap.add_argument("--out", default="rivers.json")
    ap.add_argument("--colors", default="", help="Name:#hex,Name:#hex overrides")
    args = ap.parse_args()

    try:
        from shapely.geometry import shape
        from shapely.ops import nearest_points
    except ImportError:
        sys.exit("need shapely: pip install --break-system-packages shapely")

    want = [w.strip() for w in args.rivers.split(",") if w.strip()]
    overrides = {}
    for part in args.colors.split(","):
        if ":" in part:
            n, c = part.split(":", 1)
            overrides[norm(n)] = c.strip()

    data = json.load(open(args.geojson))
    feats = data["features"] if isinstance(data, dict) else data

    # group features by normalised name
    by_name = defaultdict(list)
    for f in feats:
        p = f.get("properties", {}) or {}
        for key in ("name", "name_ne"):
            n = norm(p.get(key))
            if n:
                by_name[n].append(f)

    rivers = []
    missing = []
    for w in want:
        key = norm(w)
        actual, is_missing = resolve_name(key, by_name)
        if is_missing or actual is None:
            missing.append(w)
            continue
        matches = by_name.get(actual, [])
        if not matches:
            missing.append(w)
            continue
        # collect line segments (lon, lat)
        segs = []
        for f in matches:
            g = shape(f["geometry"])
            geoms = list(g.geoms) if g.geom_type == "MultiLineString" else [g]
            for line in geoms:
                coords = list(line.coords)
                if len(coords) >= 2:
                    segs.append(coords)
        # Same name can be DIFFERENT rivers (e.g. two 'Likhu Khola' 100 km
        # apart). Group segments into connected components (endpoints within
        # ~2 km) and keep only the longest component; report the rest.
        def start(s): return s[0]
        def end(s): return s[-1]
        comps = []
        for s in segs:
            placed = False
            for comp in comps:
                if any(seg_dist_deg(a, b) < 0.02
                       for a in (start(s), end(s))
                       for seg in comp for b in (start(seg), end(seg))):
                    comp.append(s); placed = True; break
            if not placed:
                comps.append([s])
        def comp_len(comp):
            return sum(math.hypot(s[i + 1][0] - s[i][0], s[i + 1][1] - s[i][1])
                       for s in comp for i in range(len(s) - 1))
        comps.sort(key=comp_len, reverse=True)
        if len(comps) > 1:
            print(f"  ! {w}: {len(comps)} separate same-name rivers in file; "
                  f"kept longest ({len(comps[0])} segs), skipped {len(comps) - 1}")
        remaining = comps[0][:]
        # order segments upstream -> downstream: chain by endpoint proximity
        # upstream-most segment = its start is not near any other segment's end
        def upstream_score(s):
            return min((seg_dist_deg(start(s), end(o)) for o in remaining if o is not s),
                       default=0)
        first = max(remaining, key=upstream_score)
        ordered = [first]; remaining.remove(first)
        cur_end = end(first)
        while remaining:
            # next segment whose start OR end is nearest to cur_end; flip if needed
            best, best_d, flip = None, 1e9, False
            for s in remaining:
                for cand, fl in ((start(s), False), (end(s), True)):
                    d = seg_dist_deg(cur_end, cand)
                    if d < best_d:
                        best, best_d, flip = s, d, fl
            if best_d > 0.05:  # > ~5 km gap: still append, warn
                print(f"  ! gap {best_d:.3f} deg chaining {w}")
            ordered.append(list(reversed(best)) if flip else best)
            remaining.remove(best)
            cur_end = end(ordered[-1])
        pts_lonlat = [c for s in ordered for c in (s if s is ordered[0] else s[1:])]
        pts = [lonlat_to_px(lon, lat) for lon, lat in pts_lonlat]
        pts = rdp(pts, 4)
        L = path_len(pts)
        mid = pts[len(pts) // 2]
        rivers.append({
            "id": key, "name_en": w, "name_ne": None,
            "d": path_d(pts), "lengthPx": round(L, 1),
            "length_km": None,
            "source": {"x": round(pts[0][0], 1), "y": round(pts[0][1], 1),
                       "lon": pts_lonlat[0][0], "lat": pts_lonlat[0][1]},
            "mouth": {"x": round(pts[-1][0], 1), "y": round(pts[-1][1], 1),
                      "lon": pts_lonlat[-1][0], "lat": pts_lonlat[-1][1]},
            "label": {"x": round(mid[0], 1), "y": round(mid[1], 1)},
            "_pts": pts, "_lonlat": pts_lonlat,
        })
        # keep the file's own name_ne / length if present
        p0 = matches[0].get("properties", {}) or {}
        rivers[-1]["name_ne"] = p0.get("name_ne") or w
        rivers[-1]["length_km"] = p0.get("length_km")

    # confluences: each river's mouth -> nearest point on another river (<500 m)
    from shapely.geometry import LineString, Point
    lines = {r["id"]: LineString(r["_lonlat"]) for r in rivers}
    confluences = []
    seen_pairs = set()
    for r in rivers:
        mx, my = r["mouth"]["lon"], r["mouth"]["lat"]
        for other in rivers:
            if other["id"] == r["id"]:
                continue
            pair = tuple(sorted((r["id"], other["id"])))
            if pair in seen_pairs:
                continue
            p1, p2 = nearest_points(lines[other["id"]], Point(mx, my))
            # nearest_points(line, point) returns (on_line, point)
            d_deg = math.hypot(p1.x - mx, p1.y - my)
            if d_deg < 0.005:  # ~500 m
                seen_pairs.add(pair)
                x, y = lonlat_to_px(p1.x, p1.y)
                confluences.append({
                    "id": f"conf-{r['id']}-{other['id']}",
                    "name_ne": "", "name_en": "",
                    "rivers": [r["id"], other["id"]],
                    "lon": round(p1.x, 4), "lat": round(p1.y, 4),
                    "x": round(x, 1), "y": round(y, 1),
                    "frame": 0, "labelDx": 0, "labelDy": -70, "manual": False,
                })
    # colours: longest first. Every river gets a colour NO other river uses
    # while the palette lasts (the whole point: rivers must not be confused);
    # only when rivers outnumber palette colours do we fall back to reusing
    # a colour that no confluence-neighbour uses.
    neighbours = defaultdict(set)
    for c in confluences:
        a, b = c["rivers"]
        neighbours[a].add(b); neighbours[b].add(a)
    used = {}
    used_colours = set()
    for r in sorted(rivers, key=lambda r: -r["lengthPx"]):
        if norm(r["name_en"]) in overrides:
            used[r["id"]] = overrides[norm(r["name_en"])]
            used_colours.add(used[r["id"]])
            continue
        taken = {used[n] for n in neighbours[r["id"]] if n in used}
        pick = None
        for col in PALETTE:
            if col not in used_colours:
                pick = col; break
        if pick is None:
            for col in PALETTE:
                if col not in taken:
                    pick = col; break
        used[r["id"]] = pick
        used_colours.add(pick)
    main_key = norm(args.main) if args.main else None
    for i, r in enumerate(rivers):
        r["color"] = used[r["id"]]
        is_main = main_key and r["id"] == main_key
        r["width"] = 12 if is_main else 7
        # default draw timing (override from script timing later)
        r["drawStart"] = 0 if is_main else 60 + i * 30
        span = 90 if is_main else 60
        r["drawEnd"] = r["drawStart"] + span
        del r["_pts"], r["_lonlat"]
    for c in confluences:
        c["frame"] = max(rivers[i]["drawEnd"] for i, r in enumerate(rivers)
                         if r["id"] in c["rivers"]) if rivers else 0

    json.dump({"rivers": rivers, "confluences": confluences},
              open(args.out, "w"), ensure_ascii=False, indent=1)

    print(f"== prep_rivers report ==")
    print(f"rivers requested: {len(want)}  found: {len(rivers)}  missing: {missing or 'none'}")
    for r in rivers:
        print(f"  {r['name_en']:14s} {str(r['length_km']):>7} km  "
              f"lenPx {r['lengthPx']:>8.0f}  colour {r['color']}  width {r['width']}")
    print(f"confluences computed: {len(confluences)}")
    for c in confluences:
        print(f"  {c['rivers'][0]} + {c['rivers'][1]}  at ({c['lon']}, {c['lat']})")
    print(f"wrote {args.out}")

if __name__ == "__main__":
    main()
