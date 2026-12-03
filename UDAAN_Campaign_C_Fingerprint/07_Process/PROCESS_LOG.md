# Direction C "One of a Kind": process log

Built in parallel with direction B. It reuses the Option E pipeline: Python geometry, then quick browser previews, then native Illustrator and Photoshop builds. Screenshots are in `screenshots/` and scripts in `scripts/`.

## 1. Concept
- Brief: a third direction, distinct from A (OMR bubbles turning into wings) and B (torn-paper collage of futures).
- Idea: a fingerprint is the most universal proof that no two people are alike. The print is the student; seven ridges break out and become seven paths, each in a different line style (circuit, wave, dots, brush, dash, double, solid) ending at an icon.
- Chosen to be illustration-led: one ownable mark, no dependence on stock photos, and it scales cleanly from 3840 px down to a 1200 x 628 banner.
- Type: Bricolage Grotesque (Google Fonts, OFL). Six fixed instances were made from the variable font and installed for the current Windows user.

## 2. Iterations
| Shot | What changed and why |
|---|---|
| 01 | Draft 1. Concentric loops with coloured escaping ridges. It read as a rainbow target, not a fingerprint, and the headline touched the artwork. |
| 02 | Rewrote the ridge model: whorl core, arches over the top, flat ridges below, colour only on the stretch where a ridge breaks away, gaps cut wherever a path crosses a ridge. It now reads as a fingerprint, but the outline looked like a tombstone and the paths bunched together. |
| 03 | Bigger whorl, break points spread evenly between +64° and -61°. Paths no longer crowd. |
| 04 | Rounded fingertip base and bowed bottom ridges. KV signed off; proof-point row added for parents. |
| 05 | Presentation draft: cover, identity and moodboard, KV, adaptations, two rationale slides. |
| 06 | Moodboard tile spacing, photo rings no longer overlapping, frames round the adaptations. |

Story safe area: copy and CTA sit between y=250 and y=1580.

## 3. Native build
- One build session in Illustrator and Photoshop, holding a shared lock because direction B was building in the same app instances.
- Results and checks are in section 4.

## 4. Results and checks (screenshots 07-09)
- Fonts confirmed in both apps (6 Bricolage styles each) before building.
- AI files reopened. Master KV: 1 artboard, 19 live text objects, 13 global swatches, no missing links. Adaptations: 3 artboards, 20 live text objects. Presentation: 6 artboards, 100 live text objects, 7 embedded images.
- PSD files read back with psd-tools. KV: 19 type, 121 shape, 27 group layers. Post: 6 type, 84 shape. Story: 7 type, 96 shape. Banner: 7 type, 80 shape. No raster artwork.
- AI and PSD PNG exports compared pixel by pixel: under 1% of pixels differ noticeably (anti-aliasing).
- PDF: 6 pages, 1920 x 1080, Bricolage fonts embedded.
