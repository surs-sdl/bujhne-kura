# Bujhne Kura — Progress Report (for a new Muse account)

Prepared 2026-12-01 by Muse (मुजि) for Surs, who is switching to another Muse account.
Companion file: `Bujhne_Kura_Video_Skills.md` (same folder) — the full video-editing skill texts.

## Who

- **Surs**, IT student, timezone Asia/Kathmandu. Communicates in Nepali (Devanagari or Romanized) mixed with English — replies should match that mix, direct, no fluff.
- **Channel: Bujhne Kura (बुझ्ने कुरा)**, Facebook Page (Digital creator; new — 0 followers on 2026-11-30). Tagline: "साना कुरा, ठूला बुझाइका लागि! 💡"
- Brand mark: circular black brush-stroke ring, "bujhne kura / बुझ्ने कुरा" in white serif + green underline swoosh; cover photo = Himalayan mountains at sunset. Clean logo: `~/workspace/user/files/98352_1_4k49.jpg` (1070×1070).
- **His laptop:** 16 GB RAM, 512 GB NVMe SSD, RTX 4050 6 GB VRAM — local tools (VoiceStudio, Orkas) run there, NOT on the Muse VM (1.5 shared CPU, 6 GB RAM, no GPU).
- Assistant name in the old account: **मुजि** (Muji), chosen by him 2026-11-29.

## How video work works

- Flow: he sends a topic → Muse writes the script (one flowing paragraph) → he checks/approves it → he records the voiceover himself (ElevenLabs) and sends audio + SRT + photos (filename = the person's name).
- Muse delivers: a finished, post-ready vertical MP4 — **1080×1920, 30 fps, H.264 + AAC** — with karaoke captions, motion graphics, SFX, and the FINAL CTA clip at the end.
- **Muse's built-in voice cannot generate Nepali** (refused under Nepali and Hindi codes, including Romanised text) — never offer to generate the voiceover; he supplies it.
- **No paid subscriptions, no API keys** for video work. He supplies the SRT/audio himself.
- When he says "edit video", auto-choose and combine the best skill(s) and auto-decide which effect fits each beat; output quality is the priority. Skills process **video-editing work only** — never his other conversations or private matters.
- Deliver each finished version **promptly** as soon as it is verified, with MD5 + what changed + honest nits. **New filename per version, never overwrite.**
- A terse "leave it" from him = a closed thread. Do not re-raise closed work.

## Signature rules (never break)

- Every script and video ends with the tagline: **"यस्तै यस्तै जानकारीको लागि बुझ्ने कुरालाई फलो गर्नुहोस्। साना कुरा, ठूला बुझाइका लागि।"** — after the question/comment CTA, never left out.
- **Hook rule:** the FIRST sentence of a script must name the central person, or people scroll past.
- Scripts: 40–45 s (~95–100 words at his pace); delivered as **ONE flowing paragraph**, never labelled beats ("बुँदा १, बुँदा २"). The beat plan is internal working notes only.
- **Word-sync:** every visual element is anchored to the word(s) it illustrates — nothing visible before its word starts, entrance completes within its word/phrase window (≤ ~0.2 s lag), every element visible ≥0.5 s (a millisecond flash is invisible).
- **Captions:** karaoke phrases break at meaningful pauses / sentence boundaries — clear start and end INSIDE their beat, never bleeding into the next beat.
- **Cuts:** only at meaningful beats — look at the audio waveform first; **never cut at an audio peak**; cut only where the audio is low AND the sentence has a meaningful break.
- **Maps:** **pointed (चुच्चे) Nepal everywhere** — never the pre-2020 border, never overlay the old border in final maps. Render from the JSON/GeoJSON data itself, never AI photos. Verify every pinned place's real coordinates online first; if unverifiable, leave it off. **No satellite view** — glowing / colourful outlined boundaries (Nepal gold glow, destination red glow, other countries each their own colour); the Nepal↔destination connection (plane + coins) animates as the script flows. Map perfectly straight/horizontal; smaller scale is fine if clearer.
- **Photos:** the user's labelling wins over any web-photo match; **filename = identity**. Save uploads under their ORIGINAL names (strip only the platform-added suffix, e.g. `_1_zw3k`); keep his spelling/format (even `rameshor`, `dp_aryal` vs `dp-aryal`). A numeric-only filename → ask him to name it first, never guess from content.
- **First-build bar:** v6 quality must be in the FIRST build — motion in every frame (the focal subject itself moving, not just a living background), content audit at 2 fps, SFX at landing times. Do not wait for his corrections to reach the bar. Judge by the finished video, not by claims. He measures the work against Claude Sonnet (best code right now) — design concept-first from the script's meaning.
- **Delivery gate:** verify the DELIVERED MP4 itself (hash + exact-moment frames + gap scan + audio) before claiming anything; a claimed fix not visible in the delivered file is not a fix.
- **CTA:** use his own clip `CTA_BujhneKura_FINAL.mp4` with the ORIGINAL sound, frame 0 aligned to the tagline's first spoken word "यस्तै...". One CTA only, never a code-built CTA + the clip back-to-back.
- **Audio:** voiceover clear and main; SFX subtle (10–20%), BGM light (5–12%) ducked under voiceover; no clipping, no sudden jumps. Main-region max typically −2.1 dB.
- **"Different" (his clarification):** being inspired by a reference is fine, some frames may be taken as reference — just don't make EVERY frame identical. Route/transport beats must be map-based visual storytelling with animated transport, never boring static diagrams.

## Videos delivered (all MD5s re-verified on disk 2026-12-01)

| Video | File | MD5 | Status |
|---|---|---|---|
| Malaysia / DP Aryal explainer — v13 | `~/workspace/malaysia-dp-aryal/Malaysia_DP_Aryal_v13.mp4` | `ae4aeeb336792ef566c6dfe2bbc5739d` | DELIVERED 2026-12-01, current. Verdict: "okay thikai xa not so good not so bad" (lukewarm, no fix requested, no v14 in progress) |
| Simultaneous-elections explainer — v6 | `~/workspace/election-simultaneous/Election_Simultaneous_v6.mp4` | `d0e8c2b9a156d8c282647dd20e411224` | DELIVERED 2026-11-30. Verdict: "ओके बेटर छ". Awaiting his reaction; no open work |
| Balen India/China flat-vector — v4 | `~/workspace/balen-flat-vector/Balen_FlatVector_v4.mp4` | `f7d6c75ce7593e9c9b334ab498e4930f` | Accepted as final ("ठिकै छ") |
| IGP / Dan Bahadur Karki explainer — v4 | `~/workspace/explainer/IGP_Explainer_v4.mp4` | `5dca300dfe67a89c74aafe0cfd5a6806` | Final |
| Smallest-10 districts map zoom — v5; Nepal→TIA zoom — v3 | `~/workspace/balen-india-china-visit/` | — | Delivered. Do NOT deliver Smallest10 v3/v4 (LOD strip / old border) |
| Rijal Collection reel | — | — | Delivered; the "fixed" v2 was byte-identical to v1 (owned the error); user said "Leave it as is" — CLOSED |
| Game Stick ads v1/v2 | — | — | Delivered; v2 recommended |
| FINAL CTA (his own Gemini clip) | `~/workspace/bujhne-kura/CTA_BujhneKura_FINAL.mp4` | `bb7354ae6c5d12469b01ce597b93d37d` | 5.6 s, 1080×1920, 30 fps. The standard end-card; my v1–v5 CTAs are superseded. Note: the clip itself says "Digital crestor" (AI-garbled) — pre-existing, not mine to fix |

**Malaysia v10→v13 path (so the next account doesn't re-deliver a bad version):** v10 NOT delivered (two trailing `//` code comments rendered as on-screen text in B10/B13); v11 NOT delivered (B6 195px + B10 195px empty bands); v12 NOT delivered (B6 fixed to 141px but B10 regressed to 286px); **v13 fixes B10 with 3 red "?" badges under the Giant "?" (140px)**. All 8 of his 09:36–09:41 feedback points are addressed in v13. v1, v9–v12 kept on disk, never overwritten.

## Current state (2026-12-01 ~11:25)

- **No video build in progress.** Malaysia v13 is the latest deliverable; no v14 requested.
- **News briefing crons:** morning ~04:00 + evening ~19:00 daily (Nepali news, top 3–5 stories ranked for explainer value, one line what happened + one line angle/hook each). Next: evening briefing 2026-12-01 19:00.
- **Subscription:** no paid plan; free weekly limit **100% used**; resets **Dec 6, 07:22 AM +0545**; additional tokens 10B left, 0% used. He will not take a paid subscription.
- **Goals:** Malaysia video goal still open (delivered, awaiting any further reaction); daily news briefings ongoing; two goals CLOSED at his request 2026-11-30 (Nijgadh map zoom v2 re-render; Balen India/China five-version pick) — do not re-raise either.
- **Learning arrangement:** he keeps sending reference videos over time; analyse each frame by frame and fold the learning into the flat-vector-explainer skill / future videos.

## GitHub backup (2026-12-01)

Public repo: **https://github.com/surs-sdl/bujhne-kura** (account `surs-sdl`).
All 48 video skills, docs, project files, small map JSONs, the FINAL CTA clip
and the skill fonts/models are in it, plus the big map JSONs that fit
(01-world, 02-asia, 03-nepal, 05-rivers). `photos/` is ONE flat folder
(24 unique photos, no subfolders — find any photo by searching its filename).
**Photo-check rule:** before building any video, check `photos/` in the repo
first; download what is there, and list what is missing for the user to
provide — never guess, substitute or generate a photo.
**Could NOT be uploaded as plain files:** GitHub's web upload rejects
files over 25 MB and the connector fails above ~4.5 MB — so the three big
map files are stored gzipped instead: `09-nepal-constituencies.json.gz`
(5.2 MB, pointed), wards as `06-nepal-wards.json.gz.part00–01` (2 chunks)
and roads as `08-nepal-roads.json.gz.part00–05` (6 chunks). Recovery is
lossless (`cat *.part* > file.json.gz && gunzip`, MD5s in `maps/RECOVER.md`).
**Deleted, not backed up:** `09-nepal-constituencies-original.json` (old
border + 12 extra features; deleted 2026-12-01 at the user's instruction,
copy in trash, recoverable 30 days) and `world-countries.json` (subyfly
TopoJSON, old pre-2020 border; replaced by `01-world-pointed.json`).
**Watermark rule (user, 2026-12-01):** if a photo carries a news portal /
TV / organisation watermark or logo, crop it out before use — never show
another outlet's watermark/logo in a video. In the pipeline skill.

## Key verified facts (do not re-flag)

- **Malaysia case:** 750,000+ Nepali workers illegally charged 100 ringgit each for health/BMS tests; ~Rs 2.37 bn collected, Rs 1.69 bn transferred to Malaysia in **17 transactions** (Feb 2020–Feb 2024) via Micro Tech → Bestinet. **11 arrested**, incl. ex-labour ministers **Rameshwar Rai Yadav** (Nov 2019–Dec 2020) and **Sher Bahadur Kunwar** (Jun–Dec 2022, in CIB custody), ex-chief secretary **Eaknarayan Aryal** (in CIB custody). **DP Aryal** (current Speaker; labour minister Jan 2023 and Mar–Jul 2024): over ~Rs 21 crore went to Malaysia in his tenures; **CIB has NOT formally investigated him**; the recovered file bears **no signature of his** — transfer decisions were signed by then-labour secretary Eaknarayan Aryal. **DP Aryal and Eaknarayan Aryal are DIFFERENT people** (same surname). DP = blue patterned topi, grey suit.
- **Election script facts:** Ravi proposed simultaneous local + provincial elections to PM Balen at Budhanilkantha, Mangsir 10, ~5h meeting; one election costs Rs 30–35 bn; Congress + RPP positive — My Republica editorial "No Shortcuts to Democratic Process" (26 Nov 2026) states verbatim the RPP backed simultaneous elections, so **do NOT flag the RPP line again**; Oli/Prachanda insist on full 5-year terms; local term ends May 2027, provincial Nov 2027. Script: `~/workspace/election-simultaneous/script-final.txt`; voiceover 66.85 s; tagline's first word "यस्तै" at 61.34 s → FINAL CTA at 61.34 s.
- **Photo identities (his labelling wins):** 98373 = **Gyanendra Shahi (RPP)** — NOT Ravi Lamichhane (v1/v2 mislabelled him; a subagent's web-photo "verification" was wrong, he caught it). 98370 = Gagan Thapa (Congress); 98375 = Prachanda; 98376 = KP Oli; 98377 = Balen+Ravi handshake; IGP photo = **Manoj KC** (police head). Malaysia photos in `~/workspace/malaysia-dp-aryal/photos/` under original names (`dp-aryal.jpg` close-up, `dp_aryal.jpg` podium, `speaker_dp-aryal_with_PM_balen-shah.jpg`, `igp-manoj-kc.jpg`, `Eak_Narayan_Aryal.png`, `ek-narayan-aryal_signature.jpg`, `ex_minister_rameshor_rai_yadav.jpg` — his spelling "rameshor" kept, `ex_minister_sher-bahadur-kunwar.jpg`, `TIA_workers_heading_to_terminal_for_foreign_employment.jpeg`, `cib_office.jpg`).

## Environment (this VM)

- Remotion project `~/workspace/explainer/remotion/` (Remotion 4.0.547, Node v24.22.1). Render: `cd ~/workspace/explainer/remotion && npx remotion render src/index.js <CompId> <output.mp4> --codec=h264 --concurrency=2`. Do NOT pass `--browser-executable`.
- **Easing lesson (critical):** `Easing.inOut` / `Easing.out` are factories — always `Easing.inOut(Easing.quad)` / `Easing.out(Easing.quad)`; passing them bare returns NaN and blanks frames mid-transition.
- **Remotion layout bug:** invisible (opacity-0) spans still occupy layout space — in helpers, return null when progress ≤ 0, don't just set opacity 0.
- rembg venv `~/workspace/explainer/cutout_env/` — use `new_session('u2net')` (default `bria-rmbg-2.0` OOM-kills on this 6 GB VM).
- Gap-scan tool: `~/workspace/election-simultaneous/scan_gaps.py <video.mp4> <workdir>` — per-frame luma + frame diff at 10 fps; flags near-black, near-static, low-motion stretches. **It measures pixel motion, not content — always pair it with a 2 fps content audit.**
- ffmpeg `tpad` lesson: never use `tpad` for a hold after a `concat` — it clones a BLACK frame. Use `loop` or a zoompan Ken Burns push-in on the held frame.
- `/tmp` is ephemeral — VM restarts wipe it AND pip packages (shapely/pyproj had to be reinstalled). Keep render/update scripts in the workspace, not /tmp.
- Canonical map files in `~/workspace/data/`: `nepal-pointed.geojson`, `world_10_nnfu-pointed.json`, `asia_9_jus2-pointed.json`, `nepal_8_splh-pointed.json`. Pointed Nepal = union of the 77 acesmndr districts (lon 80.051–88.205, lat 26.348–30.471). Caveat: Kalapani/Lipulekh/Limpiyadhura fall OUTSIDE even the pointed outline.
- Other map data: `~/workspace/data/maps/` — 09 constituencies (165 federal), 10 national parks, 11 airports (65 points; **Pokhara IATA trap: PKR = old domestic, PHH = new international**), 12 peaks (165 points; Everest 8,849 m). Nijgadh: 13 wards, 289.9 km² (Ward 4 largest 73.6 km², Ward 5 12.0 km², Ward 7 smallest 3.5 km²).
- VoiceStudio/Orkas research (2026-11-30, laptop-only, no install decision): VoiceStudio local ElevenLabs alternative, Nepali listed but untested, weights CC-BY-NC; Orkas local-first editor, generation needs paid credits/own keys after 500 free. Browser Muse cannot control his laptop desktop.

## Skills

- Full skill texts: **`Bujhne_Kura_Video_Skills.md`** (same folder). Canonical stack: `nepali-explainer-pipeline` (pipeline + v6 bar) → `flat-vector-explainer` (visual grammar, 40+ patterns) → `video_delivery_gate` (verification). Registry: `~/workspace/custom-skills/INDEX.md`.
- One stable name per job; a new version overlays the old (update the existing skill or mark it superseded), old version kept as backup, never deleted. 48 custom skills total (catalog in the skills file).
- `nepali-news-explainer` is superseded (kept as backup); `explainer-video` has a note to use the pipeline skill for his Nepali videos.

## Open threads / do not reopen

- Election v6: delivered, verdict "ओके बेटर छ" — nothing open unless he asks.
- Rijal reel: "Leave it as is" — CLOSED.
- IGP skill-stacked rebuild: rejected, closed with "छोड".
- Two goals closed 2026-11-30 (Nijgadh zoom v2, Balen five-version pick) — do not re-raise.
- Malaysia v13: delivered, lukewarm verdict, no v14 requested.
