# Reels Safe Zone — Bujhne Kura (1080×1920)

Measured from the original Deuba-convention reel screenshot
(`user/files/103055_2_yfa2.jpg`, 945×2048; video frame y120–1800).
Facebook's own UI is the reference: Reels header on top, like/comment/share
rail on the right, page-name + caption overlay at the bottom.

## Boundary (green box) — everything video goes inside this

| Edge | % | px (1080×1920) | What sits beyond it |
|---|---|---|---|
| Top | **5% from top** | y = 96 | Reels header (back, search, profile) |
| Bottom | **18% from bottom** | y = 1574 | Page name + caption overlay |
| Right | **13% from right** | x = 940 | Like / comment / share rail |
| Left | **4% from left** | x = 43 | design margin |

Safe box: x 43–940, y 96–1574 → **897 × 1478 px (83% wide × 77% tall)**.

Inside the box: captions, karaoke text, titles, animations, images — sabai.

## Static zones (amber) — messy places, center-aligned

- **Top strip (0–5%)**: video title, center-aligned.
- **Bottom strip (18%, y 1574–1920)**: page name / video title, center-aligned.
  This is where FB puts its own page-name + caption, so keep your own static
  details here and centred — nothing else.

## CTA rail (red, right 13%, y 58–94%)

- **NO TEXT** here — like/comment/share buttons cover it.
- Image MAY extend here, **centered** on the rail.

## Files

- `Reels_SafeZone_1080x1920.png` — transparent overlay for editing
  (CapCut / Remotion: put it on top while composing, hide before export).
- `Reels_SafeZone_GUIDE.png` — same layout on black, for viewing/sharing.

## Reel data extracted from the screenshot (2026-12-06)

- Page: Bujhne Kura · Facebook Reels · 3 likes · "AI content" label
- Topic tag: कांग्रेस • विभाजन
- Headline: देउवा पक्षले छुट्टै महाधिवेशन
- Person: शेरबहादुर देउवा (photo label)
- Photo tag: देउवा पक्ष
- Dates: २१, २२, २३ — मंसिर २१ देखि २३ सम्म
- Venue: खुलामञ्च
- Bottom pill: छुट्टै महाधिवेशन गर्दैछ
- Caption: एउटै पार्टी, दुई सभापति! देउवा र गगन… / देउवा पक्षले मंसिर २१ देखि २३ सम्म खुलामञ्चमा छुट्टै महाधिवेशन गर्दैछ,

Note: in this reel the blue pill sits at ~16% from bottom — inside the FB
overlay zone — which is why it collides with the "Bujhne Kura" page name.
Inside the 18% boundary it would not clash.
