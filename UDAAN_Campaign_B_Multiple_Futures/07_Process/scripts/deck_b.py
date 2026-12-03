"""Version B presentation slides (1920x1080) + campaign board. MOD=deck_b bash b/r.sh <name> <shot>"""
import json, sys, os
from geo2 import *
from scenes_b import bg, headline, FOC
ROOT = 'C:/Users/Kalvig/AppData/Local/Temp/claude/7ef84d9702bc57cf/c0db155d-bd43-4ccb-856c-896245194c18/scratchpad/'
W, H = 1920, 1080
P = 'b/ph/'

def wrap(s, font, size, width):
    out, line = [], ''
    for wd in s.split(' '):
        t = (line+' '+wd).strip()
        if tw(t, font, size) > width and line: out.append(line); line = wd
        else: line = t
    out.append(line); return out
def para(name, s, x, y, width, size=24, font=IR, color='navy', lead=None):
    L = wrap(s, font, size, width); lead = lead or size*1.4
    return text(name, CR.join(L), x, y, size, font, color, lead=lead), y+(len(L)-1)*lead
def placed(n):
    """Final PNG if built, else preview, else None."""
    for f in (f'b/final/{n}.png', f'b/build/{n}_preview.png'):
        if os.path.exists(ROOT+f): return f
    return None
def panel(x, y, w, h, c='cream', r=22, name='panel'): return path(name, rect(x, y, w, h, r), c)
def card(n, x, y, w, h, r=16):
    f = placed(n)
    k = [path('shadow', rect(x+4, y+10, w, h, r), 'shadow', op=.16, blur=18), path('card', rect(x, y, w, h, r), 'white')]
    if f: k.append(image(n, f, x, y, w, h, rect(x, y, w, h, r)))
    else: k += [path('placeholder', rect(x, y, w, h, r), 'grey'), text('placeholder label', n, x+w/2, y+h/2, 18, IM, 'navy', just='c')]
    return group('Card / '+n, k)
def photo(name, f, box, focus=(.5, .5), zoom=1.0, r=14):
    x0, y0, x1, y1 = box; x, y, w, h = cover(f, box, focus, (.5, .5), zoom)
    return image(name, f, x, y, w, h, rect(x0, y0, x1-x0, y1-y0, r))
def label(s, x, y, size=30, color='navy'): return text(s, s, x, y, size, MXB, color, -10)
def title(s, x=70, y=100, size=50): return text('TITLE', s, x, y, size, MXB, 'navy', -10)
def chip(s, x, y, h, size):
    w = tw(s, IM, size)+h*.9
    return group('Chip / '+s, [path('pill', rect(x, y, w, h, h/2), 'lilac'), text(s, s, x+w/2, y+h/2+size*.36, size, IM, 'navy', just='c')]), w

REFS = [('Hiker at golden hour', P+'m_hiker.jpg', (.5, .5), 1.0), ('Warm abstract form', P+'m_curves.jpg', (.5, .5), 1.0), ('Sketchbook', P+'m_sketch.jpg', (.5, .5), 1.0),
        ('Hoop and sky', P+'m_hoop.jpg', (.4, .5), 1.0), ('Code at night', P+'m_code.jpg', (.5, .45), 1.0), ('Paint texture', P+'m_paint.jpg', (.5, .5), 1.0),
        ('Explorer', P+'astro_b.jpg', FOC['astro_b'], 2.0), ('Books', P+'m_books.jpg', (.5, .55), 1.0)]
SW = [('#2B2D72', 'navy'), ('#7B61FF', 'purple'), ('#FF6B6B', 'coral'), ('#FFC844', 'yellow'), ('#59C4B0', 'teal'), ('#F7F5EE', 'cream')]
ROWS = [(ic_target, 'Why this direction?',
         'It shows personalised futures through one simple metaphor: one student, many paths. Each torn strip is a different future (space, art, photography, sport, code) growing out of the same moment of curiosity. The hand-made collage feels closer to a student\'s notebook than to a coaching-centre ad.'),
        (ic_people, 'How it appeals to both audiences?',
         'Students see themselves: real teenagers doing things they love, labelled in handwriting rather than marks. Parents see structure: a calm navy palette, a clear headline and four named benefits (personalised learning, mentorship, career exploration, skills) that say there is a guided plan behind the freedom.'),
        (ic_layers, 'Ensuring consistency?',
         'A fixed system: six colours, two typefaces, one icon set, the torn-strip collage and templates for every format. Strips always rise left to right, handwriting is used only for short labels and the yellow brush only highlights the campaign line. Layered AI and PSD masters let designers swap photos without changing structure.'),
        (ic_arrow, 'What to explore further?',
         'Real student stories as films and shorts, cast from Udaan\'s own learners. An interactive career-discovery quiz that builds each student\'s own collage. A motion version where the strips tear in one by one, and regional-language versions of the headline.')]

# ---------------------------------------------------------------- slides
def cover_slide():
    q = lambda Lx, T, Hh, x1=1990, sl=.2: [(Lx, T), (x1, T-sl*(x1-Lx)), (x1, T+Hh-sl*(x1-Lx)), (Lx-Hh*.12, T+Hh+Hh*.02)]
    st = group('TORN STRIPS', [strip('Strip / Explore', q(1120, 120, 330), P+'astro_b.jpg', FOC['astro_b'], (.55, .48), 1.0, 21, 1.0, (1, 0, 0, 1)),
                               strip('Strip / Create', q(1060, 420, 320), P+'paint.jpg', FOC['paint'], (.6, .5), 1.1, 22, 1.0, (1, 0, 0, 1)),
                               strip('Strip / Capture', q(1010, 710, 330), P+'camera.jpg', FOC['camera'], (.6, .5), 1.1, 23, 1.0, (1, 0, 0, 1)),
                               strip('Strip / Build', q(980, 1000, 300), P+'laptop.jpg', FOC['laptop'], (.6, .5), 1.2, 24, 1.0, (1, 0, 0, 1))])
    lab = group('HANDWRITTEN LABELS', [scribble_label('Explore', 1560, 150, 62, -12, [(1560, 175), (1520, 190), (1495, 225)], 4.5),
                                       scribble_label('Create', 1600, 430, 58, -12, [(1600, 455), (1560, 470), (1535, 505)], 4.5),
                                       scribble_label('Capture', 1620, 720, 58, -12, [(1620, 745), (1580, 760), (1555, 795)], 4.5)])
    left = [logo(110, 205, 100), group('KICKER', [path('dash', rect(112, 300, 34, 4), 'navy'), text('PROJECT UDAAN', 'PROJECT UDAAN', 160, 312, 28, ISB, 'navy', 40)]),
            headline(110, 450, 590, 720, 720, 620, .5),
            text('direction', 'Campaign direction: Multiple Futures', 112, 860, 32, ISB, 'navy'),
            text('meta', 'Art Director assignment  ·  Emporiom Digital', 112, 905, 26, IR, 'navy')]
    return dict(name='B_01_Cover', w=W, h=H, kids=[bg(W, H), st, lab]+left)

def mood():
    k = [path('page', rect(0, 0, W, H), 'white'), title('Visual Identity & Moodboard')]
    # palette + type
    k.append(panel(60, 135, 880, 570))
    k.append(label('Colour Palette', 95, 190))
    for i, (hx, n) in enumerate(SW):
        x = 95+i*140
        k.append(group('Swatch / '+hx, [path(n, rect(x, 215, 118, 118, 20), hx, 'grey' if n == 'cream' else None, 2 if n == 'cream' else 0), text('hex', hx, x+59, 365, 20, IM, 'navy', just='c')]))
    k.append(label('Typography', 95, 440))
    k += [text('Aa Montserrat', 'Aa', 110, 585, 150, MXB, 'navy', -10), text('name', 'Montserrat', 112, 635, 32, MXB, 'navy'), text('use', '(Bold, Headlines)', 112, 672, 22, IR, 'navy'),
          path('divider', rect(495, 470, 2, 210), 'navy', op=.2),
          text('Aa Inter', 'Aa', 545, 585, 150, IR, 'navy'), text('name', 'Inter', 547, 635, 32, ISB, 'navy'), text('use', '(Regular, Supporting)', 547, 672, 22, IR, 'navy')]
    # graphic language + mood + image notes
    k.append(panel(980, 135, 880, 570))
    k.append(label('Graphic Language', 1015, 190))
    scrap = [(1265, 240), (1440, 228), (1452, 318), (1272, 330)]
    k += [group('Brush highlights', [brush('purple brush', 1020, 240, 190, 70, 'purple', 5, -6), brush('yellow brush', 1070, 268, 170, 62, 'yellow', 7, -4)]),
          group('Torn paper', [path('shadow', torn_quad([(x+4, y+8) for x, y in scrap], 31, 5, 10), 'shadow', op=.18, blur=8), path('scrap', torn_quad(scrap, 31, 5, 10), 'grey')]),
          arrow('Hand-drawn arrow', [(1510, 330), (1560, 290), (1620, 268), (1680, 272)], 6, 'navy', 26),
          burst('Burst lines', 1720, 330, 40, 100, [35, 60, 85], 7, 'navy')]
    for s, x in (('Brush highlight', 1100), ('Torn paper', 1360), ('Hand-drawn arrow', 1595), ('Burst lines', 1775)):
        k.append(text('caption', s, x, 385, 19, IM, 'navy', just='c'))
    k.append(path('rule', rect(1015, 415, 810, 2), 'navy', op=.12))
    k.append(label('Mood & Personality', 1015, 465))
    x = 1015
    for s in ('Aspirational', 'Youthful', 'Diverse', 'Personal', 'Future-Ready'):
        g, w = chip(s, x, 490, 50, 21); k.append(g); x += w+12
    k.append(label('Image Treatment', 1015, 600, 26))
    k.append(para('image notes', 'Warm golden-hour colour. Real teenagers mid-action, eyes up or busy, never posed at a desk. Photos are torn into strips and layered like a paper collage.', 1015, 638, 810, 21)[0])
    # references
    k.append(panel(60, 730, 1800, 320))
    k.append(label('Moodboard / Visual References', 95, 783))
    gw = (1730-7*14)/8
    for i, (n, f, foc, z) in enumerate(REFS):
        x0 = 95+i*(gw+14)
        k.append(photo('Ref / '+n, f, (x0, 810, x0+gw, 1020), foc, z))
    return dict(name='B_02_Moodboard', w=W, h=H, kids=k)

def kvslide():
    f = placed('UDAAN_B_Master_KV')
    k = [image('Master KV', f, 0, 0, W, H)] if f else [path('placeholder', rect(0, 0, W, H), 'grey')]
    return dict(name='B_03_Master_KV', w=W, h=H, kids=k)

def caption(icon, t1, t2, x, y):
    return group('Caption / '+t1, [icon(x, y-34, .44, 'coral' if icon is ic_insta else 'navy', 3.4), text('format', t1, x+56, y-12, 24, ISB, 'navy'), text('size', t2, x+56, y+18, 20, IR, 'navy')])
def adapt():
    k = [path('page', rect(0, 0, W, H), 'white'), panel(40, 40, 1840, 1000), title('Digital Adaptations', 80, 112)]
    k += [card('UDAAN_B_Instagram_Post_1080x1080', 80, 160, 680, 680), card('UDAAN_B_Instagram_Story_1080x1920', 800, 160, 382.5, 680),
          card('UDAAN_B_Digital_Banner_1200x628', 1222, 160, 618, 323.4)]
    k += [caption(ic_insta, 'Instagram Post', '1080 × 1080 px', 80, 910), caption(ic_insta, 'Instagram Story', '1080 × 1920 px', 800, 910),
          caption(ic_monitor, 'Digital Advertising Banner', '1200 × 628 px', 1222, 545)]
    notes = [('What stays', 'Logo top-left, the yellow-brush campaign line, torn strips rising left to right, handwritten labels and the navy CTA.'),
             ('What adapts', 'Post: girl and strips share the square. Story: "One Platform. Multiple Futures." over a golden-hour hiker, CTA kept above the bottom interface zone. Banner: the boy and three strips, copy cut to one line.')]
    y = 640
    for h, t in notes:
        k.append(text(h, h, 1222, y, 26, MXB, 'purple', -10)); p, y2 = para(h+' text', t, 1222, y+38, 610, 21); k.append(p); y = y2+70
    return dict(name='B_04_Adaptations', w=W, h=H, kids=k)

def rationale():
    k = [path('page', rect(0, 0, W, H), 'white'), panel(40, 40, 1840, 1000), text('TITLE', 'Creative Rationale', 80, 120, 50, MXB, 'navy', -10),
         text('subtitle', "(Art Director's Perspective)", 80+tw('Creative Rationale', MXB, 50, -10)+18, 120, 30, IR, 'navy')]
    y = 175
    for i, (ic, q, a) in enumerate(ROWS):
        cy = y+105
        k.append(group('Row / '+q, [path('icon disc', ell(140, cy, 52), 'lilac'), ic(140-34, cy-34, .68, 'purple', 4.2),
                                    text('question', CR.join(wrap(q, ISB, 30, 360)), 225, cy-8 if len(wrap(q, ISB, 30, 360)) == 1 else cy-26, 30, ISB, 'navy', lead=38),
                                    para('answer', a, 640, cy-50, 1180, 23, lead=33)[0]]))
        if i < 3: k.append(path('divider', rect(80, y+212, 1760, 2), 'navy', op=.12))
        y += 214
    return dict(name='B_05_Rationale', w=W, h=H, kids=k)

def board():
    BW, BH = 1920, 1280
    k = [path('page', rect(0, 0, BW, BH), 'white')]
    f = placed('UDAAN_B_Master_KV')
    k.append(group('KV', [path('shadow', rect(24, 30, 1340, 754, 18), 'shadow', op=.14, blur=16)]+([image('Master KV', f, 20, 20, 1340, 753.75, rect(20, 20, 1340, 753.75, 18))] if f else [path('placeholder', rect(20, 20, 1340, 754, 18), 'grey')])))
    # identity panel
    x0 = 1384
    k += [panel(x0, 20, 516, 754), text('h', 'Visual Identity & Moodboard', x0+24, 68, 28, MXB, 'navy', -10), label('Colour Palette', x0+24, 112, 21)]
    for i, (hx, n) in enumerate(SW):
        x = x0+24+i*80
        k += [path(n, rect(x, 128, 66, 66, 12), hx, 'grey' if n == 'cream' else None, 2 if n == 'cream' else 0), text('hex', hx, x+33, 218, 13.5, IM, 'navy', just='c')]
    k += [label('Typography', x0+24, 268, 21), text('Aa', 'Aa', x0+40, 352, 78, MXB, 'navy', -10), text('n', 'Montserrat', x0+40, 386, 21, MXB, 'navy'), text('u', '(Bold, Headlines)', x0+40, 410, 17, IR, 'navy'),
          path('div', rect(x0+258, 290, 2, 130, 0), 'navy', op=.2), text('Aa', 'Aa', x0+290, 352, 78, IR, 'navy'), text('n', 'Inter', x0+290, 386, 21, ISB, 'navy'), text('u', '(Regular, Supporting)', x0+290, 410, 17, IR, 'navy'),
          label('Graphic Language', x0+24, 465, 21),
          brush('purple brush', x0+30, 492, 120, 46, 'purple', 5, -6), brush('yellow brush', x0+64, 510, 104, 40, 'yellow', 7, -4),
          path('scrap', torn_quad([(x0+200, 495), (x0+320, 488), (x0+328, 550), (x0+204, 556)], 31, 4, 8), 'grey'),
          arrow('arrow', [(x0+350, 560), (x0+385, 530), (x0+430, 518)], 4, 'navy', 18), burst('burst', x0+450, 560, 24, 62, [35, 60, 85], 5, 'navy'),
          label('Mood & Personality', x0+24, 625, 21)]
    x, y = x0+24, 645
    for s in ('Aspirational', 'Youthful', 'Diverse', 'Personal', 'Future-Ready'):
        g, w = chip(s, x, y, 38, 17)
        if x+w > x0+500: x, y = x0+24, y+48; g, w = chip(s, x, y, 38, 17)
        k.append(g); x += w+10
    # refs row
    k += [panel(20, 800, 1880, 170), label('Moodboard / Visual References', 44, 838, 22)]
    gw = (1832-7*12)/8
    for i, (n, f2, foc, z) in enumerate(REFS):
        xx = 44+i*(gw+12); k.append(photo('Ref / '+n, f2, (xx, 852, xx+gw, 955), foc, z, 10))
    # adaptations
    k += [panel(20, 986, 820, 280), label('Digital Adaptations', 44, 1022, 22),
          card('UDAAN_B_Instagram_Post_1080x1080', 44, 1038, 196, 196, 10), card('UDAAN_B_Instagram_Story_1080x1920', 258, 1038, 110.25, 196, 10), card('UDAAN_B_Digital_Banner_1200x628', 386, 1038, 374.5, 196, 10),
          text('c', 'Post 1080 × 1080  ·  Story 1080 × 1920', 44, 1256, 18, IM, 'navy'), text('c2', 'Banner 1200 × 628', 386, 1256, 18, IM, 'navy')]
    # rationale
    k += [panel(860, 986, 1040, 280), text('h', 'Creative Rationale', 884, 1022, 22, MXB, 'navy', -10), text('s', "(Art Director's Perspective)", 884+tw('Creative Rationale', MXB, 22, -10)+10, 1022, 18, IR, 'navy')]
    short = ['One student, many paths: each strip is a different future.', 'Students see themselves; parents see a guided plan.',
             'Six colours, two typefaces, one collage system, templates.', 'Student films, career quiz, motion, regional languages.']
    for i, ((ic, q, a), sh) in enumerate(zip(ROWS, short)):
        yy = 1060+i*50
        assert tw(sh, IR, 18) < 1880-1268, sh
        k += [path('disc', ell(904, yy, 19), 'lilac'), ic(904-13, yy-13, .26, 'purple', 2.2), text('q', q, 936, yy+6, 18, ISB, 'navy'), text('a', sh, 1268, yy+6, 18, IR, 'navy')]
    return dict(name='B_06_Campaign_Board', w=BW, h=BH, kids=k)

FN = dict(B_01_Cover=cover_slide, B_02_Moodboard=mood, B_03_Master_KV=kvslide, B_04_Adaptations=adapt, B_05_Rationale=rationale, B_06_Campaign_Board=board)
SL = lambda: [f() for f in FN.values()]
if __name__ == '__main__':
    from svg import write
    for n in (sys.argv[1:] or list(FN)):
        sc = FN[n](); json.dump(sc, open(f'b/build/{sc["name"]}.json', 'w')); write(sc, f'b/build/{sc["name"]}.svg')
