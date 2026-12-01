# River Draw-On Animation Skill

Reusable Remotion skill: animate rivers drawing themselves along their real
geometry on a map, each river in its own distinct colour, with a pin at every
confluence. Built for geography explainers (Nepal or world), any river
system, any script — no hard-coded rivers, colours, or names.

## When to use

- A geography video needs rivers shown on a map: one river system, several
  tributaries, a confluence/triveni, a river's journey from source to mouth.
- The user supplies (or the script names) rivers; the skill draws them from
  real GeoJSON geometry, not hand-drawn paths.

## Inputs (what the user / script provides)

1. **River list** — names in the script (e.g. `Sunkoshi, Tamor, Arun,
   Dudhkoshi, Likhu, Tamakoshi, Indrawati, Bhotekoshi`), or a basin name.
2. **River geometry** — a GeoJSON file with river lines. Default source:
   `~/workspace/user/files/nepal-rivers-8038_11_aul1.geojson` (8,038 rivers,
   fields `name`, `name_ne`, `class`, `order`, `length_km`, `basin`,
   `districts`, `flows_into`). Any other river GeoJSON works if it has a
   name field and LineString/MultiLineString geometry.
3. **District/province geometry** (optional, for the basemap) — mesaugat
   `nepal-districts-new.geojson`, or any boundary GeoJSON.
4. **Basemap tiles** (optional) — satellite (Esri World Imagery) or dark
   hillshade; see the map-zoom pipeline in the smallest-10 project.
5. **Script timing** — when each river should start drawing (from the SRT /
   chapter timing). If not given, tributaries draw in upstream-to-downstream
   order, staggered by 0.4–0.8s.

## Colour rule (user's decision — do not hard-code one colour per river)

- **No fixed colour per river.** Every river gets its own colour so two
  rivers are never confused and a confluence is readable.
- **Auto-assign from a palette** (in `prep_rivers.py`), greedy by
  confluence adjacency: two rivers that meet at a confluence must never
  share a colour; prefer maximum contrast between neighbours.
- **Palette (readable on dark and satellite maps):**

  | # | colour | hex |
  |---|--------|-----|
  | 1 | sky blue | `#38BDF8` |
  | 2 | amber | `#FBBF24` |
  | 3 | pink | `#F472B6` |
  | 4 | emerald | `#34D399` |
  | 5 | violet | `#A78BFA` |
  | 6 | orange | `#FB923C` |
  | 7 | cyan | `#22D3EE` |
  | 8 | lime | `#A3E635` |
  | 9 | rose | `#FB7185` |
  | 10 | teal | `#2DD4BF` |

- **User override:** the script may name a colour for any river
  (`color: "#..."` in `rivers.json`); the auto-assigner keeps overrides and
  re-colours only the rest.
- **Main stem vs tributary:** the main stem gets the widest stroke
  (10–14px at district zoom); tributaries 5–8px; small kholas 3–4px.
  Width, not only colour, must separate main stem from tributary.
- **Glow:** each river gets a soft same-colour glow stroke underneath
  (stroke-width × 2.2, opacity 0.35) so it reads on busy satellite imagery.

## Confluence pins (user's decision)

- **Every confluence gets a pin**, not just a label: a pulsing ring +
  a map pin + the confluence name (e.g. `त्रिवेणी`, `चतरा`).
- Confluences are **computed** in `prep_rivers.py`, not hand-placed: a
  tributary's downstream endpoint is matched to the nearest point on the
  river it flows into (tolerance 500 m). The pin sits at that matched point.
- If the script names a confluence the geometry does not produce (e.g. the
  file's river ends before the real confluence), place it by supplied
  coordinates and flag it in the prep report as `manual`.
- Pin animation: pin pops in (spring, 12 frames) when the second river's
  drawing reaches the confluence; ring pulses twice (scale 1 → 1.8,
  opacity 0.8 → 0), then settles to a static pin + label.
- Label placement: offset the label away from both river strokes
  (default up-right); if two confluence labels would overlap, stagger
  their offsets (see `labelOffsets` in `rivers.json`).

## Data prep — `prep_rivers.py`

```
python3 prep_rivers.py --geojson <rivers.geojson> --rivers Sunkoshi,Tamor,Arun \
    --main Sunkoshi --out rivers.json
```

What it does:

1. Loads the GeoJSON, matches rivers by `name` (case-insensitive, also
   tries `name_ne`); reports **missing names** — never silently drop one.
   If a name matches several features (segments), merges them into one
   MultiLineString, ordered upstream → downstream by endpoint proximity.
2. Projects lon/lat to **Web Mercator z12 pixels** (same projection as the
   smallest-10 project, so river paths align with district paths and
   satellite mosaics):
   `px = (lon+180)/360 * 256 * 4096`,
   `py = (1 - asinh(tan(lat))/π)/2 * 256 * 4096`.
3. RDP-simplifies each river to tolerance **4 px** (z12 space).
4. Builds SVG path strings (`d`) + per-river `lengthPx`, `centroid`,
   `source` (upstream endpoint) and `mouth` (downstream endpoint).
5. Computes confluences (see above) → `confluences: [{id, name_ne,
   name_en, rivers: [a, b], lon, lat, x, y, manual: bool}]`.
6. Auto-assigns colours (greedy, confluence-adjacency constraint).
7. Writes `rivers.json` + prints a report: rivers found/missing, total
   length per river, confluences found/manual, colours assigned.
   **Read the report before rendering; a missing river is a script error,
   not a render detail.**

## Remotion component — `RiverDraw.jsx`

`<RiverDraw rivers={...} confluences={...} camera={...} frame={...} />`
inside the same SVG `<g>` camera transform used by the map-zoom projects
(camera = centre + log(scale) keyframes, `Easing.inOut(Easing.quad)` —
never bare `Easing.inOut`, which returns NaN; see the easing lesson in
`~/AGENTS.md`).

- **Draw-on:** each river `<path>` uses
  `strokeDasharray = lengthPx`, `strokeDashoffset = interpolate(draw,
  [0, 1], [lengthPx, 0])` with `Easing.out(Easing.quad)`. `draw` goes
  0 → 1 over the river's draw window (duration ∝ length, 60–150 frames).
- **Flow direction:** upstream → downstream. The path string must be
  ordered that way (prep step 1 guarantees it); verify with a still at
  50% draw — the drawn half must be the upstream half.
- **Stagger:** tributaries start after the main stem has drawn past their
  confluence point (or on script timing if supplied).
- **Source marker:** a small dot + label at each river's source appears
  when drawing starts; a mouth label appears when drawing finishes.
- **Stroke width** scales with camera: `width / scale` so rivers keep a
  constant on-screen width while zooming (same trick as district
  boundaries in the smallest-10 project).
- **Chapter integration:** the component accepts `activeFrom`/`activeTo`
  per river so a chapter can highlight one river while dimming the rest
  (non-active rivers drop to opacity 0.25).

## Verification (before delivery — non-negotiable)

1. Still at **50% of a river's draw** — drawn half is upstream, colour
   matches `rivers.json`, no NaN/blank frame.
2. Still at **every confluence** — pin sits exactly on the meeting point
   of the two strokes, labels do not overlap.
3. Still at **district zoom** — river strokes stay readable over satellite,
   glow visible, widths sensible.
4. Extract frames **from the delivered MP4** (never trust a still render
   alone for the animation).
5. ffprobe + sha256 of the delivered file before sending it.

## Files in this skill

- `SKILL.md` — this file.
- `RiverDraw.jsx` — the Remotion component (copy into the project's
  `src/`, import rivers data as JSON).
- `prep_rivers.py` — GeoJSON → `rivers.json` (geometry, colours,
  confluences).
- `palette.json` — the colour palette + auto-assign rules.

## Limits

- Geometry is only as good as the source file: if the file's river stops
  at the Nepal border (e.g. Arun's Tibet stretch), the drawn river stops
  there too. Flag it in the prep report; do not invent geometry. Either
  get a cross-border source or end the draw at the border with a
  "तिब्बततर्फ" label.
- Whisper word-timing is needed for karaoke captions over river narration;
  the draw timing itself only needs the SRT's sentence timing.
