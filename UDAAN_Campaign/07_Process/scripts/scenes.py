"""KV + adaptations as scene trees. Run: python scenes.py -> build/*.json + build/*.svg"""
import json, math, random, os
from geo import *
X, N, SN, SX, CD = 'AnekLatinExpanded-ExtraBold', 'AnekLatin-ExtraBold', 'AnekLatinSemiCondensed-ExtraBold', 'AnekLatinSemiExpanded-ExtraBold', 'AnekLatinCondensed-ExtraBold'
MED, SEMI, REG, XB = 'AnekLatin-Medium', 'AnekLatin-SemiBold', 'AnekLatin-Regular', 'AnekLatinExpanded-Bold'
CR = chr(13)
CAP = .66  # cap height / em (Anek Latin), refined below
HERO = dict(w=1876, h=3033, shoulder=(.50, .40), file='build/hero_duo.png')

def scribble(cx, cy, R, sw, seed=3, ang=-32, over=1.06):
    """Ballpoint fill: one continuous zig-zag that colours past the edge of the bubble."""
    rnd = random.Random(seed); a = math.radians(ang); pts = []; y = -R*1.0; s = 1
    while y < R*1.02:
        half = math.sqrt(max(R*R-y*y, 0))
        j = half*over+rnd.choice([0, .02, .03, .05, .09, .15])*R+R*.05
        pts.append((s*j, y+rnd.uniform(-.25, .25)*sw)); y += sw*rnd.uniform(.28, .46); s = -s
    out = [(cx+px*math.cos(a)-py*math.sin(a), cy+px*math.sin(a)+py*math.cos(a)) for px, py in pts]
    return smooth(out, False, .05)

def flight(pts, sw, name='Flight path (D to E)'):
    """Ballpoint flight path with arrow head. pts = smooth anchor list."""
    (x1, y1), (x2, y2) = pts[-2], pts[-1]; a = math.atan2(y2-y1, x2-x1); h = sw*4.2
    head = poly([(x2-h*math.cos(a-.6), y2-h*math.sin(a-.6)), (x2, y2), (x2-h*math.cos(a+.6), y2-h*math.sin(a+.6))], False)
    return path(name, [smooth(pts, False, .19), head], None, 'blue', sw)

def omr_bubble(letter, cx, cy, r, color='rose', sw=None, fill='white', font=SEMI, name=None):
    sz = r*1.02
    return group(name or f'Bubble {letter}', [path('ring', ell(cx, cy, r), fill, color, sw or r*.09),
                 text(f'{letter}', letter, cx, cy+sz*.335, sz, font, color, just='c')])

def wings(bx, by, L, spread, keysL, keysR, off, ws=1, gain=None):
    """spread = list of angles top->bottom. Same angles each side, different feather each time."""
    g = []
    gain = gain or [.90, 1.0, 1.06, 1.04, .96, .84]
    for side, keys in (('Left', keysL), ('Right', keysR)):
        m = side == 'Left'; kids = []
        order = [5, 0, 4, 1, 3, 2]
        for i in order:
            a = spread[i]; dx = (-1 if m else 1)*off
            kids.append(feather(keys[i], bx+dx, by, a, L*gain[i], m, ws))
        g.append(group(side+' wing', kids))
    return group('WINGS (12 feathers, no two alike)', g)

def coverts(bx, by, off, r, rings, spread, name='Wing base (OMR bubbles)'):
    """Bubbles at the root of each wing: the feathers grow out of the answer sheet."""
    kids = []; letters = 'ABCD'; n = 0
    for m in (-1, 1):
        rs = []; ls = []
        for rad, cnt in rings:
            for i in range(cnt):
                a = math.radians(spread[0]+(spread[1]-spread[0])*i/(cnt-1))
                cx, cy = bx+m*(off+rad*math.cos(a)), by-rad*math.sin(a)
                rs.append(ell(cx, cy, r)); ls.append(text('letter', letters[n % 4], cx, cy+r*.34, r*1.02, SEMI, 'rose', just='c')); n += 1
        kids.append(group('Left bubbles' if m < 0 else 'Right bubbles', [path('rings', rs, 'white', 'rose', r*.1)]+ls))
    return group(name, kids)

def grid(x0, y0, cols, rows, dx, dy, r, skip=lambda x, y: False, op=1):
    rs = []
    for j in range(rows):
        for i in range(cols):
            x, y = x0+i*dx, y0+j*dy
            if not skip(x, y): rs.append(ell(x, y, r))
    return path('OMR bubble field', rs, None, 'paper2', max(2, r*.14), op=op)

def timing(x, y, n, w, h, gap, vert=True, name='OMR timing marks'):
    return path(name, [rect(x+(0 if vert else i*gap), y+(i*gap if vert else 0), w, h) for i in range(n)], 'ink')

def hero(cx, top, scale, clip):
    w, h = HERO['w']*scale, HERO['h']*scale
    return image('HERO student (B&W cut-out)', HERO['file'], cx-w*.5, top, w, h, clip, 'boyFloral')

def popclip(cx, cy, R, top, side):
    """clip: open above, cropped to the bubble's lower curve."""
    k = R*K
    return bez([(cx-side, top, cx-side, top, cx-side, top), (cx+side, top, cx+side, top, cx+side, top), (cx+side, cy, cx+side, cy, cx+side, cy),
                (cx+R, cy, cx+R, cy, cx+R, cy+k), (cx, cy+R, cx+k, cy+R, cx-k, cy+R), (cx-R, cy, cx-R, cy+k, cx-R, cy), (cx-side, cy, cx-side, cy, cx-side, cy)])

def logo(x, y, h, color='ink', name='LOGO Udaan Learning', mark='blue', sub=True):
    """h = mark height. Bubble + three unlike feathers; wordmark right."""
    s = h/100
    f = lambda px, py: (x+px*s, y+py*s)
    def T(e): return tx(e, f, s)
    m = [path('feather 1', tfeather(rect(0, -11, 66, 22, 11), 34, 62, 80), 'mari'),
         path('feather 2', tfeather(bez([(0, 0, 0, 0, 14, -19), (70, 0, 52, -17, 52, 17), (0, 0, 14, 19, 0, 0)]), 37, 64, 45), 'rose'),
         path('feather 3', [tfeather(rect(i*17, -8.5, 15, 17), 38, 69, 10) for i in range(4)], 'green'),
         path('bubble', ell(31, 69, 29), mark)]
    size = h*.80
    k = [group('mark', [T(e) for e in m]), text('wordmark', 'udaan', x+h*1.14, y+h*(.70 if sub else .86), size, X, color, track=-20)]
    if sub:
        k.append(text('descriptor', 'LEARNING', x+h*1.18, y+h*1.0, h*.235, 'AnekLatin-Bold', color, track=245))
    return group(name, k)
def tfeather(sub, bx, by, ang):
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    return xf(sub, lambda px, py: (bx+px*ca+py*sa, by-px*sa+py*ca))

def cta(x, y, h, label, size, pad=None, fill='blue', name='CTA button'):
    pad = pad or h*.46; w = tw(label, 'AnekLatin-Bold', size)
    aw = h*.34; W = pad+w+h*.30+aw+pad
    ax = x+pad+w+h*.30; cy = y+h/2; sw = h*.065
    return group(name, [path('pill', rect(x, y, W, h, h/2), fill), text('label', label, x+pad, y+h/2+size*.315, size, 'AnekLatin-Bold', 'white'),
        path('arrow', [poly([(ax, cy), (ax+aw, cy)], False), poly([(ax+aw*.58, cy-aw*.42), (ax+aw, cy), (ax+aw*.58, cy+aw*.42)], False)], None, 'white', sw)]), W

def headline(x, y, size, lead, lines, color='ink', name='HEADLINE'):
    """lines: list of [(word, font, colour)...]. Each word is its own live text object set at a different width."""
    kids = []
    for i, ln in enumerate(lines):
        cx = x
        for wd, font, col in ln:
            if wd == ' ':
                cx += size*.20; continue
            kids.append(text(wd, wd, cx, y+i*lead, size, font, col or color, track=-15)); cx += tw(wd, font, size, -15)
    return group(name, kids)

KL = ['pencil', 'piano', 'leaf', 'tape', 'film', 'brush']
KR = ['bat', 'pixels', 'testtube', 'sound', 'dna', 'ruler']
SUP = ['A, B, C and D were never the only answers. Udaan helps students', 'in Classes 8–12 discover their strengths, with personal mentors,', 'career guidance and learning built around them.']

def wing_set(cx, sy, L, off, spread, ws=1, gain=None, cov=((.345, 5), (.48, 7)), rr=.056):
    k = [wings(cx, sy, L, spread, KL, KR, off, ws, gain)]
    if cov:
        k.append(coverts(cx, sy, off, L*rr, [(L*q, n) for q, n in cov], (spread[0], spread[-1])))
    return k

def fit(segs, width):
    gaps = .20*sum(w == ' ' for w, _, _ in segs)
    return width/(sum(tw(w, f, 1, -15) for w, f, c in segs if w != ' ')+gaps)

def lockup(x, width, lines, base):
    """Justified lockup: every line set to the same measure, so every line is a different size."""
    kids = []
    for ln, y in zip(lines, base):
        sz = fit(ln, width); cx = x
        for wd, f, col in ln:
            if wd == ' ':
                cx += sz*.20; continue
            kids.append(text(wd, wd, cx, y, sz, f, col or 'ink', track=-15)); cx += tw(wd, f, sz, -15)
    return group('HEADLINE', kids)

L4 = [[('The future', SX, None)], [('is not', SX, None)], [('one-', CD, 'blue'), ('size-', X, 'blue')], [('fits-', CD, 'blue'), ('all.', X, 'blue')]]
L1 = [('The future', SX, None), (' ', 0, 0), ('is not', SX, None)]

def option_e(cx, cy, R, sw, st, ring):
    return group('OPTION E (filled in, past the edge)', [path('bubble', ell(cx, cy, R), 'blue'),
        path('ballpoint scribble', scribble(cx, cy, R, sw), None, 'blue', st), path('printed bubble outline', ell(cx, cy, R*.985), None, 'rose', ring)])

def e_mark(x, y, r):
    return group('E marker', [path('ring', ell(x, y, r), 'blue', 'white', r*.14), text('E', 'E', x, y+r*.342, r*1.02, SEMI, 'white', just='c')])

def kv():
    W, H = 3840, 2160; cx, cy, R = 2890, 1490, 560; sy = 1030; sc = .515; top = 490
    sp = [77, 59, 42, 25, 8, -9]; ry = 1500
    bg = group('BACKGROUND (answer sheet)', [path('paper', rect(0, 0, W, H), 'paper'), grid(1900, 110, 17, 16, 126, 130, 40), timing(60, 120, 24, 30, 64, 84)])
    h = headline(225, 620, 284, 238, L4)
    row = group('OPTIONS A-D (one size)', [omr_bubble(l, x, ry, 88) for l, x in zip('ABCD', (315, 555, 795, 1035))])
    fp = flight([(1160, ry), (1400, ry-18), (1600, ry-100), (1660, ry-190), (1570, ry-230), (1510, ry-140), (1620, ry-20), (1850, ry+46), (2040, ry+38), (2190, ry+10)], 15)
    c, cw = cta(225, 1892, 136, 'Find your Option E', 68)
    sup = text('SUPPORTING COPY', CR.join(SUP), 228, 1694, 56, MED, 'ink', lead=70)
    return dict(name='UDAAN_Master_KV', w=W, h=H, kids=[bg, group('HERO', [option_e(cx, cy, R, 60, 30, 12)]+wing_set(cx, sy, 1110, 70, sp, 1.32, [.9, 1, 1.04, .98, .96, .88])+[hero(cx-10, top, sc, popclip(cx, cy, R, 300, 760)), e_mark(cx-R-6, ry, 98)]), h, fp, row, sup, c, logo(228, 140, 170)])

L2 = [('one-', CD, 'blue'), ('size-', X, 'blue'), ('fits-', CD, 'blue'), ('all.', X, 'blue')]
def post():
    W = H = 1080; cx, cy, R = 712, 808, 246; top = 372; sc = .236; sy = top+.352*3033*sc; ry = 818
    bg = group('BACKGROUND (answer sheet)', [path('paper', rect(0, 0, W, H), 'paper'), grid(40, 400, 14, 9, 78, 80, 25), timing(60, 1050, 9, 24, 11, 42.6, False)])
    h = lockup(58, 964, [L1, L2], (196, 308))
    row = group('OPTIONS A-D (one size)', [omr_bubble(l, x, ry, 35) for l, x in zip('ABCD', (95, 178, 261, 344))])
    c, _ = cta(58, 952, 68, 'Find your Option E', 31)
    sup = text('SUPPORTING COPY', CR.join(['A, B, C and D were', 'never the only answers.']), 60, 892, 31, MED, 'ink', lead=36)
    return dict(name='UDAAN_Instagram_Post_1080x1080', w=W, h=H, kids=[bg, group('HERO', [option_e(cx, cy, R, 28, 14, 6)]+wing_set(cx, sy, 540, 32, [57, 43, 30, 17, 4, -10], 1.34, [.62, .78, .95, 1.05, 1.07, 1.0], ((.30, 4), (.43, 6)), .046)+[hero(cx-5, top, sc, popclip(cx, cy, R, 200, 345)), e_mark(cx-R-2, ry, 42)]), h, row, sup, c, logo(60, 36, 60)])

def story():
    # Instagram story safe area: content between y=250 and y=1580
    W, H = 1080, 1920; cx, cy, R = 624, 1098, 280; top = 626; sc = .258; sy = top+.352*3033*sc
    bg = group('BACKGROUND (answer sheet)', [path('paper', rect(0, 0, W, H), 'paper'), grid(40, 660, 14, 16, 78, 82, 25), timing(26, 60, 43, 12, 26, 42.5)])
    h = lockup(84, 912, [L1, L2], (448, 558))
    row = group('OPTIONS A-D (one size)', [omr_bubble(l, 130, y, 39) for l, y in zip('ABCD', (1094, 1180, 1266, 1352))])
    c, _ = cta(84, 1486, 90, 'Find your Option E', 43)
    sup = text('SUPPORTING COPY', 'A, B, C and D were never the only answers.', 86, 1462, 39, MED, 'ink', lead=48)
    ey = 1238; ex = cx-math.sqrt(R*R-(ey-cy)**2)
    return dict(name='UDAAN_Instagram_Story_1080x1920', w=W, h=H, kids=[bg, group('HERO', [option_e(cx, cy, R, 32, 16, 7)]+wing_set(cx, sy, 690, 38, [62, 46, 31, 17, 4, -10], 1.3, [.52, .66, .88, .95, .95, .90], ((.30, 4), (.43, 6)), .046)+[hero(cx-6, top, sc, popclip(cx, cy, R, 400, 400)), e_mark(ex-4, ey, 47)]), h, row, sup, c, logo(84, 254, 82)])

def banner():
    W, H = 1200, 628; cx, cy, R = 900, 440, 170; top = 112; sc = .165; sy = top+.352*3033*sc; ry = 452
    bg = group('BACKGROUND (answer sheet)', [path('paper', rect(0, 0, W, H), 'paper'), grid(596, 34, 16, 15, 40, 42, 13), timing(20, 36, 22, 10, 20, 25.8)])
    h = headline(62, 182, 88, 74, L4)
    row = group('OPTIONS A-D (one size)', [omr_bubble(l, x, 458, 25) for l, x in zip('ABCD', (89, 155, 221, 287))])
    fp = flight([(322, 458), (400, 452), (460, 424), (478, 398), (452, 388), (438, 414), (470, 446), (550, 462), (610, 460), (682, 452)], 4.6)
    c, _ = cta(62, 544, 52, 'Find your Option E', 25)
    sup = text('SUPPORTING COPY', 'Mentors, career guidance and learning built around you.', 63, 524, 22, MED, 'ink', lead=28)
    return dict(name='UDAAN_Digital_Banner_1200x628', w=W, h=H, kids=[bg, group('HERO', [option_e(cx, cy, R, 20, 10, 4)]+wing_set(cx, sy, 342, 22, [77, 59, 42, 25, 8, -9], 1.32, [.80, .92, 1.0, .95, .96, .88])+[hero(cx-3, top, sc, popclip(cx, cy, R, 60, 235)), e_mark(cx-R-2, ry, 30)]), h, fp, row, sup, c, logo(63, 36, 56)])

ALL = lambda: [kv(), post(), story(), banner()]
if __name__ == '__main__':
    from svg import write
    for s in ALL():
        json.dump(s, open(f'build/{s["name"]}.json', 'w')); write(s, f'build/{s["name"]}.svg')
