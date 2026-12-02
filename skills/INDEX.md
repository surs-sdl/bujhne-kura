# Custom skills — what is current (2026-11-30)

Rule (user, 2026-11-30): when a new version of a skill is built, it goes ON
TOP — it becomes the canonical one for that job. The old version is kept as
a backup, never deleted. One stable name per job; do not invent a new name
for the same job.

## The user's videos (Nepali explainers for Bujhne Kura) — canonical stack
1. `nepali-explainer-pipeline` — THE skill for new videos. End-to-end:
   transcript + audio (+ photos) → word timings → beat plan → Remotion →
   SFX → FINAL CTA → content audit + gap scan + audio + hash. V6
   first-build standard baked in. Invoke: "nepali-explainer-pipeline skill
   प्रयोग गरेर".
2. `flat-vector-explainer` — the visual grammar (style). Called by the
   pipeline skill. 40 patterns + comparison lesson + first-build quality
   bar.
3. `video_delivery_gate` — delivery verification (hash, exact-moment
   frames, content audit).

## Backups (superseded, kept — do not use for new videos)
- `nepali-news-explainer` — the first Nepali explainer style skill
  (learned from one reference video, IGP/Karki). Superseded by
  flat-vector-explainer (style) + nepali-explainer-pipeline (pipeline).
  Its patterns (hook flowchart, phone/chat UI, tension meter) live on in
  the flat-vector catalog. Kept intact as backup.
- `explainer-video` — generic product/how-it-works pipeline. For the
  user's Nepali videos use nepali-explainer-pipeline instead. Kept for
  generic explainer work.

## Separate tools (not duplicates of the above — leave alone)
- `thumbnail-design` — 9:16 dramatic thumbnails for Bujhne Kura videos.
  9 approved samples in `samples/`; faces/places from real photos in the
  repo `photos/` or provided by the user, never generated lookalikes.
- `motion-explainer` — general Remotion pipeline (science-film template).
- `news-explainer` — third-party news skill (presenter clips, sourcing,
  16:9 master; runs on video-studio-core).
- `video-explainer` — third-party marketplace skill (claude-video-kit).
- `river-draw-animation`, `remotion-*`, `video-studio-core`, etc. —
  specialist tools, each with its own job.
