"""Presentation slides (1920x1080) + brand asset sheet as scenes."""
import json, math, sys
from scenes import *
W, H = 1920, 1080
BOLD = 'AnekLatin-Bold'

def wrap(s, font, size, width):
    out = []
    for para in s.split('\n'):
        line = ''
        for wd in para.split(' '):
            t = (line+' '+wd).strip()
            if tw(t, font, size) > width and line: out.append(line); line = wd
            else: line = t
        out.append(line)
    return out
def body(name, s, x, y, width, size=24, font=MED, color='ink', lead=None):
    L = wrap(s, font, size, width)
    return text(name, CR.join(L), x, y, size, font, color, lead=lead or size*1.34), y+(len(L)-1)*(lead or size*1.34)
def paper(color='paper'): return path('paper', rect(0, 0, W, H), color)
def marks(): return timing(24, 48, 23, 12, 28, 43, name='OMR timing marks')
def title(s, y=112, size=64, color='ink'): return text('TITLE', s, 84, y, size, SX, color, track=-10)
def scene(name, kids, w=W, h=H): return dict(name=name, w=w, h=h, kids=kids)
def pimg(name, file, x, y, w, h, clip): return image(name, file, x, y, w, h, clip)

def strip():
    ks = ['pencil', 'piano', 'leaf', 'tape', 'film', 'brush', 'bat', 'pixels', 'testtube', 'sound', 'dna', 'ruler']
    hs = [235, 190, 250, 205, 225, 195, 240, 200, 245, 185, 230, 205]; an = [84, 97, 88, 95, 83, 92, 98, 86, 94, 82, 91, 96]
    return group('FEATHER STRIP', [feather(k, 170+i*146, 1120, an[i], hs[i], False, 1.4) for i, k in enumerate(ks)])

def cover():
    cx, cy, R = 1400, 640, 250
    hero_ = group('OPTION E EMBLEM', [option_e(cx, cy, R, 30, 15, 6)]+wing_set(cx, cy-40, 620, 40, [80, 62, 44, 26, 8, -10], 1.3, [.98, 1.02, 1.0, .95, .86, .78], ((.43, 6), (.54, 8)), .05)[:1]
                  + [path('bubble front', ell(cx, cy, R*.86), 'blue'), path('ring front', ell(cx, cy, R*.84), None, 'rose', 6), text('E', 'E', cx, cy+104, 310, SX, 'white', just='c')])
    return scene('01_Cover', [group('BACKGROUND', [paper(), grid(60, 60, 31, 17, 62, 62, 18)]), marks(), hero_,
        group('COPY', [text('title', 'Option E', 84, 520, 168, SX, 'blue', track=-15),
            text('campaign', 'The future is not'+CR+'one-size-fits-all.', 90, 608, 50, 'AnekLatinSemiExpanded-ExtraBold', 'ink', lead=58),
            text('meta', 'Campaign direction for Udaan Learning'+CR+'Art Director assignment, Emporiom Digital', 90, 780, 30, MED, 'ink', lead=42)]), logo(86, 110, 104)])

def mood():
    k = [group('BACKGROUND', [paper()]), marks(), title('Moodboard and art direction')]
    k.append(text('subtitle', 'An exam sheet that learns to fly.', 1860, 110, 34, SEMI, 'blue', just='r'))
    def tile(x, y, w, h, c='white'): return path('tile', rect(x, y, w, h, 22), c)
    lab = lambda s, x, y, c='rose': text('label', s, x, y, 24, BOLD, c)
    # 1 image treatment
    x, y, w, h = 84, 150, 560, 500; pw = w/3; ph_ = 336
    P = [('girlRed', 706, 978, 'mari', .315, 0, 0), ('boyGlasses', 1540, 1683, 'teal', .158, 0, 0), ('jumpA', 1612, 2737, 'rose', .110, 0, 0)]
    g = [tile(x, y, w, h)]
    for i, (f, iw, ih, c, sc, ox, oy) in enumerate(P):
        px = x+i*pw; r = path('panel', rect(px, y, pw, ph_), c)
        if i == 0: r = path('panel', bez([(x+22, y, x+10, y, x+22, y), (x+pw, y, x+pw, y, x+pw, y), (x+pw, y+ph_, x+pw, y+ph_, x+pw, y+ph_), (x, y+ph_, x, y+ph_, x, y+ph_), (x, y+22, x, y+22, x, y+10)]), c)
        if i == 2: r = path('panel', bez([(px, y, px, y, px, y), (x+w-22, y, x+w-22, y, x+w-10, y), (x+w, y+22, x+w, y+10, x+w, y+22), (x+w, y+ph_, x+w, y+ph_, x+w, y+ph_), (px, y+ph_, px, y+ph_, px, y+ph_)]), c)
        g.append(r); g.append(path('bubble', ell(px+pw/2, y+176, 78), None, 'white', 6))
        dx = {'girlRed': 10, 'boyGlasses': 28, 'jumpA': 0}[f]; dy = {'girlRed': 0, 'boyGlasses': 0, 'jumpA': -14}[f]
        g.append(pimg('Photo '+f, f'build/{f}_duo.png', px+pw/2-iw*sc/2+dx, y+ph_-ih*sc+dy, iw*sc, ih*sc, rect(px, y, pw, ph_)))
    g.append(lab('Image treatment', x+28, y+ph_+46))
    g.append(body('text', 'Cut-out portraits in ink duotone. Eyes up or off-frame, never at a desk. Colour comes from the shapes around them.', x+28, y+ph_+80, w-56, 21)[0])
    k.append(group('IMAGE TREATMENT', g))
    # 2 mood
    x, y, w, h = 84, 674, 560, 350
    g = [tile(x, y, w, h, 'ink'), lab('Mood and personality', x+28, y+50, 'mari')]
    for i, (a, b) in enumerate([('Hopeful', 'not preachy'), ('Rule-bending', 'not rule-hating'), ('Playful', 'not childish'), ('Clear', 'not corporate'), ('Indian', 'without the clichés')]):
        yy = y+108+i*50
        g += [text('trait', a, x+28, yy, 38, SX if i % 2 == 0 else CD, 'white'), text('contrast', b, x+w-28, yy, 24, MED, 'lilac', just='r')]
    k.append(group('MOOD', g))
    # 3 type
    x, y, w, h = 668, 150, 560, 500
    g = [tile(x, y, w, h), lab('Typography: Anek Latin, by Ek Type', x+28, y+46)]
    for i, (f, n, sz) in enumerate([(CD, 'Condensed', 1), (SN, 'Semi Condensed', 1), (N, 'Normal', 1), (SX, 'Semi Expanded', 1), (X, 'Expanded', 1)]):
        yy = y+120+i*60
        g += [text('specimen', 'one size', x+28, yy, 58, f, 'blue' if i % 2 else 'ink', track=-15), text('width name', n, x+w-28, yy-6, 20, MED, 'ink', just='r')]
    g.append(body('text', 'One family, many widths. The headline changes width word by word, so the type makes the point too. Copy: Medium. CTA: Bold.', x+28, y+418, w-56, 21)[0])
    k.append(group('TYPOGRAPHY', g))
    # 4 palette
    x, y, w, h = 668, 674, 560, 350
    g = [tile(x, y, w, h), lab('Colour palette', x+28, y+50)]
    sw = [('paper', 'Answer-Sheet Pink', '#FFE6E1'), ('rose', 'OMR Rose', '#F23D6D'), ('blue', 'Ballpoint Blue', '#2A2BE2'), ('ink', 'Ink', '#15123F'), ('mari', 'Marigold', '#FFB21E'), ('orange', 'Kite Orange', '#FF6B35'), ('green', 'Parrot Green', '#12A66A'), ('teal', 'Monsoon Teal', '#14B8C4')]
    for i, (c, n, hx) in enumerate(sw):
        col_, row_ = i % 2, i//2; sx = x+28+col_*262; yy = y+78+row_*66
        g += [path(n, ell(sx+25, yy+26, 25), c, 'paper2' if c == 'paper' else None, 2 if c == 'paper' else 0), text('name', n, sx+64, yy+22, 21, SEMI, 'ink'), text('hex', hx, sx+64, yy+46, 19, MED, 'ink')]
    k.append(group('PALETTE', g))
    # 5 graphic elements
    x, y, w, h = 1252, 150, 608, 500
    g = [tile(x, y, w, h), lab('Graphic language: the answer sheet', x+28, y+46)]
    g += [omr_bubble(l, x+70+i*86, y+126, 33) for i, l in enumerate('ABCD')]
    g.append(body('text', 'OMR bubbles: sameness, printed', x+390, y+120, 190, 21)[0])
    g += [group('scribble', [path('b', ell(x+104, y+258, 62), 'blue'), path('s', scribble(x+104, y+258, 62, 13), None, 'blue', 7), path('r', ell(x+104, y+258, 61), None, 'rose', 4), text('E', 'E', x+104, y+281, 70, SEMI, 'white', just='c')])]
    g.append(flight([(x+196, y+262), (x+240, y+256), (x+272, y+232), (x+276, y+208), (x+256, y+204), (x+250, y+228), (x+276, y+258), (x+318, y+264), (x+356, y+256)], 5))
    g.append(body('text', 'Option E: filled in past the line, with a ballpoint flight path', x+390, y+228, 190, 21)[0])
    g.append(timing(x+34, y+364, 10, 22, 12, 34, False)); g.append(body('text', 'Timing marks: the sheet’s edge', x+390, y+364, 190, 21)[0])
    g.append(body('text', 'Rule: the sheet stays orderly and flat. Only Option E breaks out of it. Flat vector, no gradients, no shadows.', x+28, y+442, w-56, 21)[0])
    k.append(group('GRAPHIC LANGUAGE', g))
    # 6 feathers
    x, y, w, h = 1252, 674, 608, 350
    g = [tile(x, y, w, h, 'paper2'), lab('The wing: twelve feathers, twelve futures', x+28, y+50, 'ink')]
    for i, key in enumerate(['pencil', 'piano', 'leaf', 'tape', 'film', 'brush', 'bat', 'pixels', 'testtube', 'sound', 'dna', 'ruler']):
        g.append(feather(key, x+50+i*46.2, y+252, 90, 170, False, 1.25))
        n = dict(pencil='design', piano='music', leaf='ecology', tape='fashion', film='cinema', brush='art', bat='sport', pixels='code', testtube='science', sound='audio', dna='medicine', ruler='building')
    g.append(body('text', 'Design, music, environment, fashion, cinema, art, sport, code, science, audio, medicine, architecture.', x+28, y+290, w-56, 21)[0])
    k.append(group('FEATHERS', g))
    return scene('02_Moodboard', k)

def kvslide():
    return scene('03_Master_KV', [image('Master KV (edit in UDAAN_Master_KV.ai or .psd)', 'build/final/UDAAN_Master_KV.png', 0, 0, W, H)])

def adapt():
    k = [group('BACKGROUND', [paper('white')]), title('Digital adaptations')]
    img = lambda n, x, y, w, h: image(n, f'build/final/{n}.png', x, y, w, h)
    k += [img('UDAAN_Instagram_Post_1080x1080', 84, 170, 640, 640), img('UDAAN_Digital_Banner_1200x628', 764, 170, 620, 324.5), img('UDAAN_Instagram_Story_1080x1920', 1424, 84, 432, 768)]
    for n, s, t, x, y, w in [('Post', 'Instagram post, 1080 × 1080', 'Headline becomes a two-line lockup for feed scale. A to D run straight into E.', 84, 852, 620),
                             ('Banner', 'Digital banner, 1200 × 628', 'Closest to the master. Copy drops to one line and the flight path leads to E.', 764, 536, 600),
                             ('Story', 'Instagram story, 1080 × 1920', 'Wings bleed off both edges. Copy and CTA sit clear of the interface zones.', 1424, 894, 432)]:
        k.append(group('CAPTION '+n, [text('h', s, x, y, 27, BOLD, 'ink'), body('t', t, x, y+36, w, 23)[0]]))
    k.append(group('WHAT STAYS / WHAT MOVES', [path('rule', rect(764, 650, 620, 3), 'paper2'), text('h1', 'What stays', 764, 702, 27, BOLD, 'blue'), body('t1', 'A to D, then E. Wings from the shoulders. Width-shifting headline. Blue CTA. Logo first.', 764, 738, 600, 23)[0],
        text('h2', 'What moves', 764, 832, 27, BOLD, 'blue'), body('t2', 'Wing angle and reach, headline breaks, direction of the A to D row, and how much copy each placement can hold.', 764, 868, 600, 23)[0]]))
    return scene('04_Adaptations', k)

def qa(x, y, w, q, paras, size=28, qsize=42, qcol='blue'):
    g = [text('question', CR.join(wrap(q, SX, qsize, w)), x, y, qsize, SX, qcol, track=-10, lead=qsize*1.12)]
    yy = y+len(wrap(q, SX, qsize, w))*qsize*1.12+22
    for p in paras:
        if isinstance(p, tuple):
            g.append(text('lead-in', p[0], x, yy, size, BOLD, 'ink')); yy += size*1.36; p = p[1]
        t, yy = body('answer', p, x, yy, w, size); g.append(t); yy += size*1.36+20
    return group(q, g)

def rat1():
    k = [group('BACKGROUND', [paper()]), marks(), title('Art director’s perspective')]
    k.append(qa(84, 226, 830, 'Why this visual direction?', [
        'Every Indian student knows the OMR sheet: four identical bubbles, one right answer. It is the most familiar picture of one-size-fits-all in education, so the campaign starts there and breaks it.',
        'Option E is the answer the sheet has no room for. It is coloured in past the line and grows wings. Udaan means flight, so the brand name becomes the image and the logo.',
        'The wings carry the argument. Twelve feathers are twelve different tools, and no two match. A test tube sits beside a cricket bat and a film strip, so no path ranks above another.',
        'The look is flat, graphic and built from one sheet of paper and a ballpoint. That makes it ownable in a category full of stock classrooms and gradient backgrounds.']))
    k.append(qa(1010, 226, 830, 'How does it speak to students and parents?', [
        ('Students see themselves.', 'Exam culture is turned over with a wink. Colouring outside the bubble is a small act of rebellion, and the hero looks like a classmate rather than a topper on a hoarding.'),
        ('Parents see a plan.', 'The campaign never says marks do not matter. The sheet stays; it simply stops being the only answer. Feathers point to recognisable careers, and the copy names mentors, career guidance and the classes it serves.'),
        ('Both can act on one line.', '“Find your Option E” is a dare to a student and an invitation to a parent.')]))
    k.insert(2, strip()); return scene('05_Rationale_1', k)

def rat2():
    k = [group('BACKGROUND', [paper()]), marks(), title('Art director’s perspective')]
    k.append(qa(84, 226, 830, 'How would a team stay consistent?', [
        ('Lock five things.', 'Logo and clear space, palette, Anek type, ink duotone photography, and the A to D then E device.'),
        ('Free three things.', 'The hero, the choice and order of feathers, and the crop. Variety is the idea, so it needs room.'),
        ('Work from one kit.', 'A shared asset file with the logo, twelve feathers, global swatches and OMR parts, plus layered templates for each format. New feathers join only after review.'),
        ('Sign off in three seconds.', 'Can a stranger point to the sheet, the break and the brand? If not, it goes back.')]))
    k.append(qa(1010, 226, 830, 'What would I explore on a live project?', [
        ('Cast and shoot.', 'Replace stock with real students across cities, boys and girls, each with wings built from their own interests.'),
        ('Let students build their wing.', 'A short quiz turns strengths into a personal, shareable Option E that also captures leads.'),
        ('Go multilingual.', 'Anek covers ten scripts, so Hindi, Tamil or Bangla can lead instead of being translated last.'),
        ('Animate and test.', 'Scribble fills, feathers open. Test with students and parents separately, checking that E reads unaided and nobody hears “marks do not matter”.')]))
    k.insert(2, strip()); return scene('06_Rationale_2', k)

def assets():
    w, h = 2400, 1600; k = [path('paper', rect(0, 0, w, h), 'white')]
    t = lambda s, x, y: text('label', s, x, y, 34, BOLD, 'ink')
    k += [t('Logo', 100, 110), logo(100, 170, 170), logo(850, 215, 90, name='LOGO small'), path('reverse panel', rect(1270, 130, 560, 260, 24), 'ink'), logo(1360, 210, 108, 'white', 'LOGO reversed', 'white')]
    k += [path('icon panel', rect(1880, 130, 260, 260, 56), 'paper')]
    ic = logo(1944, 180, 160, 'ink', 'APP ICON', 'blue'); ic['kids'] = ic['kids'][:1]; k.append(ic)
    k.append(path('feather panel', rect(80, 555, 2240, 610, 30), 'paper')); k.append(t('Feathers', 100, 520))
    for i, key in enumerate(FE): k.append(feather(key, 170+i*186, 1080, 90, 480, False, 1.25)); k.append(text('name', FN[key].split(' (')[1][:-1], 170+i*186, 1130, 22, MED, 'ink', just='c'))
    k.append(t('OMR kit', 100, 1250))
    k += [group('OPTIONS A-D', [omr_bubble(l, 170+i*180, 1390, 70) for i, l in enumerate('ABCD')]), group('E', [option_e(1010, 1390, 130, 24, 12, 5), text('E', 'E', 1010, 1440, 150, SEMI, 'white', just='c')]),
          flight([(1220, 1400), (1320, 1390), (1400, 1340), (1410, 1290), (1370, 1280), (1350, 1330), (1410, 1390), (1520, 1405), (1600, 1390)], 10), timing(1700, 1380, 14, 30, 18, 44, False)]
    k.append(cta(1700, 1430, 100, 'Find your Option E', 48)[0])
    return scene('UDAAN_Brand_Assets', k, w, h)

SL = lambda: [cover(), mood(), kvslide(), adapt(), rat1(), rat2(), assets()]
if __name__ == '__main__':
    from svg import write
    for s in SL():
        if len(sys.argv) > 1 and s['name'] not in sys.argv[1:]: continue
        json.dump(s, open(f'build/{s["name"]}.json', 'w')); write(s, f'build/{s["name"]}.svg')
