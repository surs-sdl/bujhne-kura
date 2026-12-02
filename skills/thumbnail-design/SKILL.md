---
name: thumbnail-design
description: Make a dramatic 9:16 vertical thumbnail for a Bujhne Kura explainer video in the style of the user's approved thumbnails — big faces, bold Devanagari headline, relevant background, evidence props, minimal centered text. Use when the user asks for a thumbnail for a video. The 9 approved samples in this skill's samples/ folder are the style reference — study them first; the user does not need to re-send references.
version: 1.2.1
---

# Thumbnail Design — Bujhne Kura 9:16 dramatic poster

**Learn the PATTERN from all the samples, not the details of any one
poster.** Every poster below is an example of the pattern, never the template.

## Samples (the style reference — study before generating)
9 approved thumbnails in `samples/` (Dec 2026). They ARE the reference, so
the user does not need to re-send references every time. Read them all
before generating a new one:
- `8cb42c41e0257b06990d70e21d173429_12.jpg` — AI jobs: worried young man +
  AI robot face, blue neon, numbered 1–5 list at the bottom (list story).
- `1022533e2474c9d9aa2cd139cc6e8af0_13.jpg` — bank scam: hooded figure +
  phone showing the fake message + bank building + money, warning
  triangles (evidence story).
- `ca0f52bf2adfd0ad749df76c64941ce3_14.jpg` — NPL: Balen + stadium +
  cricket ball and stumps (single-face, sport).
- `acd08a9df6a63f156ac180372de10897_15.jpg` — Balen warning: Balen
  namaste + PMO building + money, gavel and handcuffs at the bottom
  (single-face warning).
- `a14dcf26ee82afdcbb5f134737121a50_16.jpg` — Inam case: 3 faces +
  government building + phone evidence at the bottom (three faces).
- `Ordinance_thumbnail_v4_17.webp` — Balen vs Paudel clash: gold VS +
  ROK stamp + 3 BLOCKED ordinance cards at the bottom (clash; see the
  accent rule — this is the approved exception to one-accent).
- `file_000000004c3482119bb2d422337292cb_18.png` — Malaysia case: Balen
  on the PMO + IGP + DP Aryal behind bars, headline at the BOTTOM
  (single-face warning, headline wherever the scene leaves room).
- `file_00000000599481fda241c263c17352bb_19.png` — simultaneous
  elections: 2-vs-2 split — Ravi + Balen above (✓ हुन्छ), Oli +
  Prachanda below (✕ हुँदैन) (four faces, verdict split).
- `file_00000000c8348208bddcb57f70e5269d_20.png` — Balen China visit:
  Xi looming large above pulling puppet strings, Balen + Modi shaking
  hands below, Nepal/China/India flags (power-behind).

## Faces and places — use project assets (user, 2026-12-02)
- **"GitHub ko pics" means the project's assets, not the samples.**
  The assets live in the repo's `photos/` (GitHub
  `surs-sdl/bujhne-kura`, one flat folder — the photo-check rule in
  `nepali-explainer-pipeline` Step 0). Before generating, check
  `photos/` for the people and places the story needs, **or use the
  images the user provides in the message.** Use those real photos as
  the face/place reference for the thumbnail.
- **The samples are style reference only — never use a sample image as
  a face or place in a new thumbnail.** The samples show the STYLE
  (composition, colours, text). The faces in a new thumbnail come from
  the project assets, not from the samples.
- **Never invent a person's face from scratch.** If no real photo of a
  person exists in the repo or in the message, ask the user for one
  instead of generating a lookalike. A wrong face is worse than a
  missing thumbnail.

## The general pattern (distilled from all samples)
- **Format:** vertical 9:16, 1080×1920. One image per call.
- **Faces first:** 1–3 large faces, the story's people, prominent and
  serious. One face for a single-person story, two faces for a clash,
  three faces when three people drive the story. **4 faces only for a
  2-vs-2 verdict split** — two faces above, two below, ✓ vs ✕
  (elections sample).
- **Headline:** big bold Devanagari, 2–3 lines, white + yellow on a red
  (or black) brush stroke. A question or an exclamation — the hook of the
  story. Top, middle, or bottom — wherever the scene leaves room — never
  small, never more than one headline.
- **Background:** the story's place — a government building, a stadium,
  a bank, a courtroom, a dark sky — darkened and dramatic, so the faces
  and text pop. Storm clouds, lightning, embers, glow are the usual
  mood, matched to the story (sport = stadium lights, scam = red
  warning glow, tech = blue neon).
- **Evidence / props at the bottom:** the thing the story is about, shown
  as objects, not described in words — documents, a phone, money, a
  gavel, handcuffs, a cricket ball, a ballot box. One row of props, or
  2–3 cards if the story has 2–3 named items.
- **Accent element:** one MAIN accent per poster — a gold VS badge for a
  clash, a ✓ / ✕ for a yes/no verdict, warning triangles for a
  scam/danger story. Status stamps on the bottom cards (e.g. BLOCKED on
  every ordinance card) are card CONTENT, not accents — they may repeat
  on every card. One extra verdict stamp (e.g. ROK) may reinforce the
  main accent only when the whole story is a block/stop — the ordinance
  poster (VS + ROK stamp) is the approved example. Never stack VS +
  warning triangles.
- **Text rules:** minimal text, centered. At most 3 text blocks: the
  headline, one hook line (e.g. a question), and the card/list labels.
  Card labels may be bilingual (Devanagari title + matching English
  subtitle) — the English must say the same thing. No small fake text
  lines anywhere — the generator fills them with gibberish Devanagari.
  No extra English words the user did not ask for.
- **Names must be exact.** Check every proper name against the video's
  own wording before generating. The Devanagari title and any English
  subtitle must say the same thing.

## Pattern variants (examples, not templates)
- **Clash:** two faces facing off + VS badge + lightning + building
  behind + hook question in the middle + 3 item cards at the bottom.
- **Single-face warning:** one large face + relevant building behind +
  headline across the middle on red brush + evidence props at the bottom.
- **Evidence story:** the evidence object large in front (phone, file,
  money) + a figure behind + warning accents + short headline.
- **List story:** face + headline + a numbered 1–5 list at the bottom
  (labels only, no fake detail text inside the list rows).
- **Verdict split (2-vs-2):** two faces above with ✓, two faces below
  with ✕, ballot box between them, verdict words as the headline.
- **Power-behind:** one large looming figure above (the power pulling
  the strings, puppet strings if the story is control) + two actors
  below + the countries' flags.

## Inputs (ask only if missing)
- The video's subject + its one-line conflict or hook.
- The exact headline text he wants, or let the headline be the video's
  central question.
- The names for the bottom cards/list, if the story has named items.
- The people/places: real photos from the repo `photos/` or provided by
  the user (see "Faces and places" above). References: the samples in
  `samples/` — no need to ask him to re-send them.

## How to build it
1. **Step 0 — photos first:** check the repo `photos/` (or the images
   in his message) for the story's people and places; download the ones
   the thumbnail needs. Study the 9 samples in `samples/` for the style.
2. Generate with `media.generate_image`, prompt = the user's request
   verbatim + the reference images (real photos + the closest sample(s))
   + a Context block (subject, conflict, headline, card/list names,
   9:16, and the general pattern above — pick the variant that fits
   THIS story). Save to `~/workspace/bujhne-kura/` with a versioned name.
3. **Read the returned image yourself before presenting it.** Check:
   headline spelling, card/list names, accent present and only one,
   background matches the story, no gibberish small text, no extra or
   missing faces, no blank signboards.
4. Present it as an image attachment and list the honest nits you can
   see — do not claim it is perfect when it is not.

## Iterating
- Refine with `resume_from_snapshot_id` from the previous result, and
  describe ONLY what changes. Do not re-generate from scratch — a fresh
  generation loses good parts (an edit once lost the VS badge and the
  signboard text; another lost the VS when the hook moved).
- One user correction = one change. If he says "name only change", change
  only the name. If he says "VS also, for drama", add only the VS.
- **Edits eat good elements.** After every edit, re-check the whole
  image: accent still there? Background still right? Headline still
  correct? Cards still the right count? If an edit removed something
  good, say so and offer to restore it — do not silently ship the loss.
- Version every attempt: v1, v2, v3, v4… never overwrite a version the
  user has seen. The user says "final" when it is final — that version
  is the one to use.

## Common mistakes (do not repeat)
- Writing one specific poster's details into the skill as if they were
  the rules — the skill holds the general pattern; each poster's
  specifics live only in that poster's prompt.
- Translating a Nepali institution name into English instead of using
  its Nepali name.
- Letting the generator write small "document text" or list detail text
  — it is always gibberish; keep cards/lists to titles only.
- Stacking accents (VS + warning triangles) in one poster — one main
  accent per poster (card status stamps are content, see above).
- Presenting without reading the image first — spelling errors in
  Devanagari are visible only on inspection.
- Generating a person's face from scratch when a real photo exists in
  the repo `photos/` or was provided by the user — use the real photo.
