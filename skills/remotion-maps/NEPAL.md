# Nepal — local amendment to the remotion-maps skill (read alongside SKILL.md)

## The rule (user's standing instruction, 2026-11-30)

**Whenever Nepal appears in ANY map — Nepal-only, Asia, or world — always
use the pointed Nepal outline (चुच्चे नक्सा, Kalapani–Lipulekh–Limpiyadhura).
Never use the pre-2020 Natural Earth border for Nepal.**

Natural Earth files show Nepal's old border: at lat > 30.0 the westmost
point is ~80.72°E. The pointed outline reaches (80.52°E, 30.43°N) and the
country bbox is lon 80.051–88.205, lat 26.348–30.471.

## Canonical files (do not re-derive — use these)

| File | What it is |
|---|---|
| `assets/nepal-pointed.geojson` (also `~/workspace/data/nepal-pointed.geojson`) | Single-feature Nepal outline, union of the 77 acesmndr districts. The single source of truth for Nepal's shape. |
| `~/workspace/data/world_10_nnfu-pointed.json` | User's world file (248 features) with Nepal swapped to pointed. **Use this for world maps**, not `world-countries.json` (subyfly TopoJSON, old border, only 24 Nepal points). |
| `~/workspace/data/asia_9_jus2-pointed.json` | User's Asia file (55 features), Nepal swapped. **Use this for Asia maps.** |
| `~/workspace/data/nepal_8_splh-pointed.json` | User's Nepal file (55 features), Nepal swapped. Use for Nepal-only maps when the full-country outline is needed. |
| `~/workspace/nepal-geojson/generated-geojson/nepal-with-districts-acesmndr.geojson` | 77 districts (source of the union). Districts/provinces for inside-Nepal maps. |

Original unpatched files stay untouched in `~/workspace/user/files/`.

## Tools (in `assets/`)

- `make_pointed_nepal.py --districts <acesmndr districts> --out nepal-pointed.geojson`
  — rebuild the canonical outline (union with `make_valid` + `buffer(0)`
  cleanup; raw union throws a TopologyException on these polygons).
- `swap_nepal.py --in <any.geojson> --pointed nepal-pointed.geojson --out <patched.json>`
  — replace Nepal's feature geometry, preserving its properties (name,
  iso_a3, population, GDP). Fails loudly if no Nepal feature is found.
- `clip_neighbours.py --in <patched.json> --pointed nepal-pointed.geojson`
  — subtract the pointed Nepal polygon from India/China (and any other
  intersecting neighbour) so the old border no longer overlaps the claimed
  area. In the world/Asia files this removed 1,039.7 km² from India and
  2,181.9 km² from China.
- `fill_nepal_gaps.py --in <patched.json> --orig <original file> --pointed nepal-pointed.geojson`
  — Nepal's final geometry is the union of pointed + old NE Nepal: the two
  outlines differ in both directions (pointed sticks out 3,221.5 km² at the
  tip; old NE sticks out 2,302.4 km² along other stretches from different
  digitisation), and without this step those stretches are white gaps.
  Final Nepal area 150,327 km², bbox (80.03, 26.344, 88.205, 30.471).

**Pipeline order for a new source file: swap → clip → fill gaps.**
After all three steps, verify: Nepal–neighbour overlap = 0 and old Nepal
fully covered (both checks print in the scripts).

## How to apply in a new project

1. Country outline / world / Asia maps: load the `*-pointed.json` file,
   never the original.
2. District-level Nepal maps: mesaugat districts are fine inside the
   country, but the **country border stroke** must come from
   `nepal-pointed.geojson` (draw it on top if the district union differs).
3. Satellite mosaics: tiles are imagery, not borders — no change needed,
   but any vector Nepal overlay uses the pointed file.
4. Verify before delivery: check Nepal's bbox is lon ~80.05, lat max
   ~30.47, and look at the NW corner — the pointed spike must be visible.
