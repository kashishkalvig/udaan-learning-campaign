# Project UDAAN: process log

Running record of how the campaign files were made. Times are local, 26-11-2026. Images are in `screenshots/`, build scripts in `scripts/`.

## 1. Brief review (about 02:54)
- Read `Art Director Assignment – Emporiom Digital.pdf` (2 pages).
- Deliverables: moodboard (1 slide), master KV (1), adaptations (1080x1080, 1080x1920, 1200x628), rationale (1-2 slides). PDF or PPT plus editable sources. 48 hours from receipt.
- Additional request: editable PSD and AI files.

## 2. Tool check (02:54-02:58)
- Illustrator 2025 (29.3.1) and Photoshop 2025 (26.4.1) are installed and respond to scripting, so source files are native, not converted.
- Type family: Anek (Ek Type, OFL licence), downloaded from the Google Fonts repository.

## 3. Photo research (02:59)
- Looked at Unsplash search pages (free licence, Unsplash+ excluded) and built three contact sheets: screenshots 01-03.
- Pexels refused automated access, so it was not used.
- Shortlist (screenshot 04): the boy in the printed shirt was chosen as hero: believable age, gaze up and off-frame, clean edges.
- Cut-outs made with Photoshop Select Subject, kept as layer masks (screenshot 05).

## 4. Concept
- Chosen: Option E. OMR bubbles A to D stand for one-size-fits-all; the fifth answer breaks out and becomes wings (udaan = flight).
- Type: Anek, because its widths let the headline change size word by word.

## 5. Design iterations (screenshots 06-10, 14-16)
| Shot | What changed and why |
|---|---|
| 06 | KV draft 1. Idea reads, but the blue disc buries the wings, "all." is orphaned, copy collides with the CTA. |
| 07 | KV draft 2. Wings in front of the bubble, A to D row leads to E on a flight path. "future" touches the tape; bat looks like a crayon. |
| 08 | KV draft 3, first adaptations. KV and banner settled. Post and story collide. |
| 09-10 | Post and story recomposed with a two-line lockup; bubble rings opened up. |
| 14-15 | Presentation drafts: portrait crops, palette tile, larger rationale type. |
| 16 | Story moved inside Instagram's interface zones (content between y=250 and y=1580); brand assets sheet. |

Drafts 06-10 and 14-16 are quick browser previews from the same geometry; 11-13 and 17-20 come from Illustrator and Photoshop.

## 6. Native builds (screenshots 11-13)
- One geometry source (`scripts/geo.py`, `scenes.py`, `deck.py`) drives both `build_ai.jsx` (Illustrator) and `build_ps.jsx` (Photoshop).
- Problems fixed: bubble letters off-centre in Illustrator (11); Bezier handles reversed and open strokes closed in Photoshop (12); overlapping bubbles merged outlines in Photoshop (13, fixed by spacing them); six artboards exceeded Illustrator's canvas in one row (moved to a grid).

## 7. Final checks (screenshots 17-20)
- PDF: 6 pages, 1920 x 1080, fonts embedded.
- AI files reopened: text is live, no missing links, 14-15 global swatches each.
- PSD files read back: 35-39 live text layers, 68-70 shape layers, 1 smart object and 3 adjustment layers each.
- AI and PSD exports compared pixel by pixel: under 2% of pixels differ noticeably. The differences were not traced individually; edges and the photo's duotone maths are the likely causes.
- PNG sizes confirmed: 3840x2160, 1080x1080, 1080x1920, 1200x628.

## 8. Changes made on this computer
- 11 Anek fonts installed for the current Windows user only.
- Photoshop ruler units are set to pixels.

Scripts contain absolute paths to a temporary folder and are kept for reference, not as a ready-to-run tool.
