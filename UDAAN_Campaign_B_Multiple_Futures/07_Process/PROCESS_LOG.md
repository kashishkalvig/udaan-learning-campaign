# Version B: process log

Built on 04-12-2026 from the client's reference board (screenshot 00). Screenshots are numbered in the order they were taken.

## 1. Setup
- Folders created; Montserrat, Inter and Kalam downloaded from the Google Fonts repository (OFL).
- Static font instances were generated and renamed "UdaanMontserrat" / "UdaanInter" so they can't clash with other installed copies. They are installed for the current Windows user. Illustrator and Photoshop were restarted once, with no documents open, so they would see the fonts.
- The scratch scripts from last week had been cleared, so the pipeline was restored from Version A's `07_Process/scripts`.

## 2. Photo research (screenshots 01-05, 07)
- Unsplash free-licence searches matched to the reference: hero looking up, space, painting, camera, basketball, laptop, drone, mountain, and the eight moodboard subjects.
- First hero (laughing close-up, 05, 06) cropped to a face with no shoulders, so it didn't match the reference's over-the-shoulder pose.
- Round 2 (07): one candidate was shirtless, which is wrong for an education brand, so it was rejected. Chosen: the girl in the denim shirt smiling up at the sky. Cut out with Photoshop's Select Subject.

## 3. Master KV iterations (screenshots 06, 08-12)
| Shot | Change |
|---|---|
| 06 | First layout. Hero crop too tight, and the strips' photo crops missed their subjects. |
| 08 | New hero. Strips crop on their subjects; Create label clashed with the painter's face. |
| 09-11 | Hero rescaled to full shoulders; plane icon moved off the "n"; space strip cropped to the planet. |
| 12 | Astronaut close-up replaced with the planet-and-astronaut wide shot, so the strip reads as "space". |

## 4. Adaptations (screenshot 13)
- Post: two-line headline, three strips. Story: "One Platform. Multiple Futures." over a golden-hour hiker, as in the reference. Banner: boy with headphones plus drone, peak and a hand-drawn rocket strip.
- Fixed: the story CTA label was being placed off-canvas.

## 5. Native builds (screenshots 14, 15, 19, 20)
- Builders extended for this version: gradient fills, feathered (blurred) shadows, rotated text, and photos placed as smart objects masked to the torn edges.
- Fixed: the compass icon lost its needle in Photoshop (multi-part outline paths merged into one shape); every outlined icon is now one layer per stroke.
- Fixed: the icon labels used two centred lines, which Photoshop justified differently from Illustrator. Each line is now its own text object.
- AI and PSD exports compared pixel by pixel: under 1% of pixels differ noticeably on every format.

## 6. Presentation (screenshots 16-18, 30-35)
- Built by a parallel helper from the same pieces, then placed with the final renders. The cover, identity and moodboard slide, adaptations and rationale closely follow the reference. Page 6 is the whole reference board rebuilt.

## 7. Size and checks
- First AI saves were 82-234 MB, over GitHub's 100 MB file limit. They were re-saved without PDF compatibility, and the deck now uses downscaled photo copies. Final sizes are 35-55 MB.
- PSDs read back with psd-tools: live type layers, vector shape layers, and photos as smart objects.
- Photographer credits were confirmed on each photo's own Unsplash page; all 18 are under the free Unsplash License.
