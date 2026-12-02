# Bujhne Kura (बुझ्ने कुरा)

Backup repo for the **Bujhne Kura** Nepali explainer-video workflow — skills, maps,
photos and project files. Public, so the files can be fetched from anywhere
(including by Muse when building a video).

- Channel: Bujhne Kura (बुझ्ने कुरा) — Facebook Page. Tagline: "साना कुरा, ठूला बुझाइका लागि!"
- Videos: vertical 1080×1920, 30 fps, H.264 + AAC, motion graphics rendered with Remotion.
- Every script/video ends with: "यस्तै यस्तै जानकारीको लागि बुझ्ने कुरालाई फलो गर्नुहोस्। साना कुरा, ठूला बुझाइका लागि।"

## Layout

- `skills/` — all custom video skills. Canonical stack: `nepali-explainer-pipeline`
  (pipeline + v6 first-build bar) → `flat-vector-explainer` (visual grammar, 40+ patterns)
  → `video_delivery_gate` (verification). One stable name per job; a new version
  overlays the old, the old is kept as backup, never deleted. Registry: `skills/INDEX.md`.
- `maps/` — map data (pointed Nepal everywhere — never the pre-2020 border).
  `01-world-pointed.json`, `02-asia-pointed.json`, `03-nepal-pointed.json`,
  `04-nepal-local-bodies.json`, `05-nepal-rivers.json`, `07-nepal-districts-pointed.json`,
  `09-nepal-constituencies.json.gz` (pointed, gzipped — `gunzip` to use),
  `10-nepal-national-parks.json`, `11-nepal-airports.json`,
  `12-nepal-peaks.json`, `nepal-pointed.geojson`.
  Large files are stored gzipped and split into 20 MB chunks (GitHub web
  upload rejects files over 25 MB): `06-nepal-wards.json.gz.part00–01`
  (wards, 106 MB) and `08-nepal-roads.json.gz.part00–05` (roads, 688 MB).
  Recover with: `cat <name>.json.gz.part* > <name>.json.gz && gunzip
  <name>.json.gz` — see `maps/RECOVER.md` for the exact commands + MD5s.
  Deleted, not backed up: `09-nepal-constituencies-original.json` (old
  border + 12 extra features; user, 2026-12-01) and `world-countries.json`
  (subyfly TopoJSON, old pre-2020 border; replaced by `01-world-pointed.json`).
- `photos/` — ONE flat folder, 49 unique photos directly under `photos/`,
  no per-project subfolders (user, 2026-12-01) — find any photo by searching
  its filename. People/places already uploaded by the user, under their
  original names (Balen, Ravi, Gagan Thapa, Gyanendra Shahi, Prachanda,
  KP Oli, DP Aryal, Eaknarayan Aryal, Rameshwar Rai Yadav, Sher Bahadur
  Kunwar, IGP Manoj KC, TIA workers, CIB office, Ram Chandra Paudel,
  Rastrapati Bhawan, Samsad, Gen Z andolan, Bagmati Pradesh, KMC, CDO
  KTM, Yatayat, Malpot, passport office, Inam Sapkota, brand logo, …).
  Filename = identity; the user's labelling wins over any web-photo match.
- `projects/` — per-video working files: final script, beat plan, word timings.
- `docs/` — progress report + full skill texts (handover docs).
- `cta/` — the FINAL CTA clip (`CTA_BujhneKura_FINAL.mp4`, the user's own Gemini
  clip, original sound) + `CTA-README.md`.

## Photo rule (standing)

Before building any video from a script, list every person/place the script names
that needs a photo and check `photos/` here first. If a needed photo is NOT in
the repo, do not guess, substitute or generate one — list the missing images
and ask the user to provide them. Saved in `skills/nepali-explainer-pipeline/SKILL.md`
(Step 0 — Photo check, GitHub first).

## Updating

Skills and maps change over time — push updates to this repo (same layout) so the
next build always pulls the latest version. Videos (MP4s) are NOT stored here.
