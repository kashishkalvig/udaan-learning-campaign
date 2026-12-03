"""Version C: 'One of a Kind' - a fingerprint whose ridges leave the print and become different paths."""
import math, random, json, sys
from geo import poly, rect, ell, bez, smooth, xf, path, group, text, tw, K

CR = chr(13)
P = dict(night='#10133A', night2='#1C2160', ridge='#4E51A6', ridge2='#8587DE', lav='#C9C7FF', mist='#D9D8F0',
         saffron='#FFB000', coral='#FF5C5C', mint='#22D3A6', sky='#4CC3FF', pink='#FF7AC6', lime='#C6F04D', white='#FFFFFF', violet='#9B7BFF')
XB, CXB, B, SB, M, R = ('BricolageGrotesque-ExtraBold', 'BricolageGrotesque-CondensedExtraBold', 'BricolageGrotesque-Bold',
                        'BricolageGrotesque-SemiBold', 'BricolageGrotesque-Medium', 'BricolageGrotesque-Regular')
TAU = 2*math.pi

# ---------- fingerprint ridge geometry ----------
def ridge_pt(cx, cy, r, th, k, R0):
    """th in radians, math orientation (y up). Egg-shaped, wobbly, flatter at the base like a real print."""
    s = math.sin(th); c = math.cos(th)
    wob = 0.022*r*math.sin(3*th+0.55*k) + 0.012*r*math.sin(5*th-0.8*k) + 0.008*R0*math.sin(2*th+k)
    rx = (r+wob)*0.80*(1+0.04*math.sin(2*th))
    ry = (r+wob)*(1.10 if s > 0 else 0.90)
    x = cx + rx*c
    y = cy - ry*s
    if s < -0.55:  # flatten the bottom into near-horizontal ridges
        f = (-s-0.55)/0.45
        y = y - f*f*(ry*0.10)
    return (x, y)

def arc(cx, cy, r, k, R0, a0, a1, step=0.06):
    n = max(3, int(abs(a1-a0)/step))
    return [ridge_pt(cx, cy, r, a0+(a1-a0)*i/n, k, R0) for i in range(n+1)]

def angdist(a, b):
    d = (a-b) % TAU
    return min(d, TAU-d)

def fingerprint(cx, cy, R0, n, sw, escapes, seed=7, ridge_col=None):
    """escapes: list of dicts {k, th (deg), dest (x,y), style, col, icon, label, lside}. Returns (ridges group, tails group, icons group)."""
    rnd = random.Random(seed)
    gap = R0/n
    esc_by_k = {e['k']: e for e in escapes}
    ridges_inner, ridges_outer, ridges_own = [], [], []
    for k in range(1, n+1):
        r = gap*(k+0.6)
        # angular cuts on this ridge: where outer tails cross it, plus random natural breaks
        cuts = []
        for e in escapes:
            if k > e['k']:
                hw = (sw*2.4+gap*0.25)/r
                cuts.append((math.radians(e['th'])-hw, math.radians(e['th'])+hw))
        if k <= 3:   # loop core: open U shape
            segs = [(math.radians(-25+8*k), math.radians(205-8*k))]
        else:
            segs = [(0, TAU)]
            # natural ridge endings / bifurcation gaps
            for _ in range(rnd.choice([0, 1, 1, 2])):
                a = rnd.uniform(0, TAU); cuts.append((a, a+rnd.uniform(0.05, 0.11)))
        e = esc_by_k.get(k)
        if e:  # the escaping ridge opens at its break angle
            t = math.radians(e['th']); segs = [(t+0.05, t+TAU-0.0)]
        # apply cuts
        for c0, c1 in cuts:
            new = []
            for a0, a1 in segs:
                # normalise cut into segment range
                for off in (-TAU, 0, TAU):
                    s0, s1 = c0+off, c1+off
                    if s1 <= a0 or s0 >= a1: continue
                    if s0 > a0: new.append((a0, s0))
                    a0 = max(a0, s1)
                if a1 > a0: new.append((a0, a1))
                else: pass
            segs = [s for s in new if s[1]-s[0] > 0.04] if new else []
        subs = [smooth(arc(cx, cy, r, k, R0, a0, a1), False, 1/6) for a0, a1 in segs]
        tgt = ridges_own if e else (ridges_inner if k <= 6 else ridges_outer)
        if e: ridges_own.append(path(f'Ridge {k} ({e["label"]})', subs, None, e['col'], sw))
        else: tgt.extend(subs)
    rg = [path('Ridges outer', ridges_outer, None, ridge_col or P['ridge'], sw), path('Ridges core', ridges_inner, None, P['ridge2'], sw)] + ridges_own
    tails, icons = [], []
    for e in escapes:
        r = gap*(e['k']+0.6); t = math.radians(e['th'])
        p0 = ridge_pt(cx, cy, r, t, e['k'], R0)
        tails.append(tail(p0, t, e, sw))
        icons.append(glyph(e, sw))
    return group('FINGERPRINT (ridges)', rg), group('PATHS OUT (one per future)', tails), group('DESTINATIONS', icons)

def cubic(p0, p1, p2, p3, m=60):
    out = []
    for i in range(m+1):
        t = i/m; a = (1-t)**3; b = 3*(1-t)**2*t; c = 3*(1-t)*t*t; d = t**3
        x = a*p0[0]+b*p1[0]+c*p2[0]+d*p3[0]; y = a*p0[1]+b*p1[1]+c*p2[1]+d*p3[1]
        dx = 3*(1-t)**2*(p1[0]-p0[0])+6*(1-t)*t*(p2[0]-p1[0])+3*t*t*(p3[0]-p2[0])
        dy = 3*(1-t)**2*(p1[1]-p0[1])+6*(1-t)*t*(p2[1]-p1[1])+3*t*t*(p3[1]-p2[1])
        L = math.hypot(dx, dy) or 1; out.append((x, y, -dy/L, dx/L))
    return out

def tail(p0, t, e, sw):
    dx, dy = e['dest']; side = 1 if dx > p0[0] else -1
    ix = dx - side*e.get('iconr', sw*4.2)  # stop at the icon's edge
    out = (math.cos(t), -math.sin(t))
    L = math.hypot(ix-p0[0], dy-p0[1])
    c1 = (p0[0]+out[0]*L*0.38, p0[1]+out[1]*L*0.38)
    c2 = (ix-side*L*0.42, dy)
    pts = cubic(p0, c1, c2, (ix, dy))
    st, col, nm = e['style'], e['col'], f'Path to {e["label"].title()} ({e["style"]})'
    if st == 'solid':
        return path(nm, smooth([(x, y) for x, y, _, _ in pts], False, 1/6), None, col, sw*1.05)
    if st == 'wave':
        w = [(x+nx*sw*1.6*math.sin(i*0.9), y+ny*sw*1.6*math.sin(i*0.9)) for i, (x, y, nx, ny) in enumerate(cubic(p0, c1, c2, (ix, dy), 120))]
        return path(nm, smooth(w[::2], False, 1/6), None, col, sw*0.95)
    if st == 'dots':
        q = cubic(p0, c1, c2, (ix, dy), 400); acc = 0; dots = []; last = q[0]
        for x, y, _, _ in q:
            acc += math.hypot(x-last[0], y-last[1]); last = (x, y)
            if acc >= sw*2.6: dots.append(ell(x, y, sw*0.72)); acc = 0
        return path(nm, dots, col)
    if st == 'dash':
        q = cubic(p0, c1, c2, (ix, dy), 400); acc = 0; segs = []; cur = [q[0][:2]]; on = True; last = q[0]
        for x, y, _, _ in q:
            acc += math.hypot(x-last[0], y-last[1]); last = (x, y)
            if on: cur.append((x, y))
            if acc >= (sw*3.2 if on else sw*2.2):
                if on and len(cur) > 1: segs.append(poly([cur[0], cur[-1]], False))
                on = not on; acc = 0; cur = [(x, y)]
        return path(nm, segs, None, col, sw*1.05, 'round')
    if st == 'double':
        a = [(x+nx*sw*1.1, y+ny*sw*1.1) for x, y, nx, ny in pts]; b = [(x-nx*sw*1.1, y-ny*sw*1.1) for x, y, nx, ny in pts]
        return group(nm, [path('line 1', smooth(a, False, 1/6), None, col, sw*0.62), path('line 2', smooth(b, False, 1/6), None, col, sw*0.62)])
    if st == 'brush':
        n = len(pts); up = []; dn = []
        for i, (x, y, nx, ny) in enumerate(pts):
            w = sw*(0.35+1.65*(i/(n-1))**1.4)
            up.append((x+nx*w, y+ny*w)); dn.append((x-nx*w, y-ny*w))
        return path(nm, dict(c=True, p=smooth(up, False, 1/6)['p']+smooth(dn[::-1], False, 1/6)['p']), col)
    if st == 'circuit':
        mx = p0[0]+side*abs(dx-p0[0])*0.45; d = abs(dy-p0[1])
        y1 = p0[1]; q = [p0, (mx-side*d*0.5, y1), (mx+side*d*0.5, dy), (ix, dy)]
        if d < 1: q = [p0, (p0[0]+(ix-p0[0])*.35, dy), (p0[0]+(ix-p0[0])*.7, dy), (ix, dy)]
        return group(nm, [path('trace', poly(q, False), None, col, sw*1.0), path('pads', [ell(q[1][0], q[1][1], sw*1.3), ell(q[2][0], q[2][1], sw*1.3)], col)])
    raise ValueError(st)

def rot(sub, cx, cy, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    return xf(sub, lambda x, y: (cx+(x-cx)*c-(y-cy)*s, cy+(x-cx)*s+(y-cy)*c))

def glyph(e, sw):
    x, y = e['dest']; s = e.get('iconr', sw*4.2); col = e['col']; ic = e['icon']; k = []
    ring = path('ring', ell(x, y, s), P['night'], col, sw*0.7)
    if ic == 'code':
        k = [path('chevrons', [poly([(x-s*.18, y-s*.34), (x-s*.52, y), (x-s*.18, y+s*.34)], False), poly([(x+s*.18, y-s*.34), (x+s*.52, y), (x+s*.18, y+s*.34)], False)], None, col, sw*.55),
             path('slash', poly([(x+s*.1, y-s*.42), (x-s*.1, y+s*.42)], False), None, col, sw*.55)]
    elif ic == 'music':
        k = [path('note heads', [rot(ell(x-s*.28, y+s*.30, s*.2, s*.14), x-s*.28, y+s*.30, -20), rot(ell(x+s*.30, y+s*.18, s*.2, s*.14), x+s*.30, y+s*.18, -20)], col),
             path('stems', [rect(x-s*.12, y-s*.44, s*.09, s*.74), rect(x+s*.46, y-s*.56, s*.09, s*.74)], col), path('beam', poly([(x-s*.12, y-s*.44), (x+s*.55, y-s*.56), (x+s*.55, y-s*.40), (x-s*.12, y-s*.28)]), col)]
    elif ic == 'atom':
        k = [path('orbits', [rot(ell(x, y, s*.58, s*.22), x, y, a) for a in (0, 60, 120)], None, col, sw*.4), path('nucleus', ell(x, y, s*.12), col)]
    elif ic == 'drop':
        k = [path('paint drop', bez([(x, y-s*.55, x, y-s*.55, x+s*.08, y-s*.42), (x+s*.36, y+s*.08, x+s*.30, y-s*.12, x+s*.36, y+s*.30), (x, y+s*.48, x+s*.22, y+s*.48, x-s*.22, y+s*.48), (x-s*.36, y+s*.08, x-s*.36, y+s*.30, x-s*.30, y-s*.12)]), col)]
    elif ic == 'ball':
        pts = [(x+s*.2*math.cos(math.radians(90+72*i)), y-s*.2*math.sin(math.radians(90+72*i))) for i in range(5)]
        k = [path('ball', ell(x, y, s*.5), None, col, sw*.45), path('panel', poly(pts), col),
             path('seams', [poly([p, (x+s*.47*math.cos(math.radians(90+72*i)), y-s*.47*math.sin(math.radians(90+72*i)))], False) for i, p in enumerate(pts)], None, col, sw*.35)]
    elif ic == 'nib':
        k = [path('nib', poly([(x, y+s*.55), (x-s*.32, y-s*.05), (x-s*.18, y-s*.45), (x+s*.18, y-s*.45), (x+s*.32, y-s*.05)]), col), path('slit', [poly([(x, y+s*.5), (x, y-s*.08)], False)], None, P['night'], sw*.3), path('hole', ell(x, y-s*.12, s*.07), P['night'])]
    elif ic == 'leaf':
        k = [path('leaf', bez([(x-s*.42, y+s*.42, x-s*.42, y+s*.42, x-s*.5, y-s*.1), (x+s*.45, y-s*.45, x-s*.1, y-s*.55, x+s*.45, y-s*.45), (x-s*.42, y+s*.42, x+s*.5, y+s*.15, x-s*.42, y+s*.42)]), col),
             path('vein', poly([(x-s*.42, y+s*.42), (x+s*.2, y-s*.22)], False), None, P['night'], sw*.3)]
    elif ic == 'rocket':
        k = [path('body', bez([(x, y-s*.58, x, y-s*.58, x+s*.24, y-s*.4), (x+s*.2, y+s*.28, x+s*.24, y, x+s*.2, y+s*.28), (x-s*.2, y+s*.28, x-s*.2, y+s*.28, x-s*.24, y), (x, y-s*.58, x-s*.24, y-s*.4, x, y-s*.58)]), col),
             path('fins', [poly([(x-s*.2, y+s*.05), (x-s*.42, y+s*.4), (x-s*.2, y+s*.3)]), poly([(x+s*.2, y+s*.05), (x+s*.42, y+s*.4), (x+s*.2, y+s*.3)])], col), path('window', ell(x, y-s*.15, s*.1), P['night'])]
    kids = [ring]+k
    if e.get('label'):
        lx = x+(s+e.get('lgap', sw*2))*(1 if e.get('lside', 'r') == 'r' else -1)
        kids.append(text('label', e['label'], lx, y+e.get('lsize', sw*3)*0.36, e.get('lsize', sw*3), SB, P['white'], track=110, just='l' if e.get('lside', 'r') == 'r' else 'r'))
    return group(f'Destination: {e["label"].title() if e.get("label") else ic}', kids)

# ---------- shared parts ----------
def mark(x, y, h, col=None):
    """Logo mark: 4 ridges, the outer one escapes up-right in saffron."""
    s = h/100; cx, cy = x+46*s, y+56*s; kids = []
    for i, r in enumerate((10, 20, 30)):
        kids.append(path(f'ridge {i+1}', smooth([(cx+r*s*.85*math.cos(a), cy-r*s*math.sin(a)) for a in [math.radians(-30+j*12) for j in range(21)]], False, 1/6), None, col or P['lav'], 7*s))
    r = 40; pts = [(cx+r*s*.85*math.cos(a), cy-r*s*math.sin(a)) for a in [math.radians(-110+j*12) for j in range(19)]]
    pts += [(pts[-1][0]+10*s, pts[-1][1]-18*s), (pts[-1][0]+34*s, pts[-1][1]-30*s)]
    kids.append(path('escaping ridge', smooth(pts, False, 1/6), None, P['saffron'], 7*s))
    return group('mark', kids)

def logo(x, y, h, col='#FFFFFF', name='LOGO Udaan Learning'):
    return group(name, [mark(x, y, h), text('wordmark', 'udaan', x+h*1.02, y+h*.74, h*.86, XB, col, track=-25),
                        text('descriptor', 'LEARNING', x+h*1.06, y+h*1.06, h*.22, B, col, track=300)])

def cta(x, y, h, label, size, fill=None, tcol=None, name='CTA button'):
    w = tw(label, B, size); pad = h*.48; aw = h*.30; W = pad+w+h*.30+aw+pad
    ax = x+pad+w+h*.30; cy = y+h/2; c = tcol or P['night']
    return group(name, [path('pill', rect(x, y, W, h, h/2), fill or P['saffron']), text('label', label, x+pad, y+h/2+size*.34, size, B, c),
                        path('arrow', [poly([(ax, cy), (ax+aw, cy)], False), poly([(ax+aw*.55, cy-aw*.45), (ax+aw, cy), (ax+aw*.55, cy+aw*.45)], False)], None, c, h*.07)]), W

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

def para(name, s, x, y, width, size, font, col, lead=1.34):
    L = wrap(s, font, size, width)
    return text(name, CR.join(L), x, y, size, font, col, lead=size*lead), y+(len(L)-1)*size*lead

def headline(x, y, lines, size, lead, name='HEADLINE'):
    return group(name, [text(t, t, x, y+i*lead, size, f, c, track=-20) for i, (t, f, c) in enumerate(lines)])

def bg(W, H):
    return group('BACKGROUND', [path('night', rect(0, 0, W, H), P['night'])])

HL = [('The future is not', XB, P['white']), ('one-size-', XB, P['saffron']), ('fits-all.', XB, P['saffron'])]
SUB = 'No two fingerprints match. No two futures should either.'
BODY = 'Udaan helps students in Classes 8–12 find what they are good at, with personalised learning, subject mentors and career guidance built around them.'
DEST = [('CODE', 'code', 'circuit', 'sky'), ('MUSIC', 'music', 'wave', 'pink'), ('SCIENCE', 'atom', 'dots', 'mint'),
        ('ART', 'drop', 'brush', 'coral'), ('SPORT', 'ball', 'dash', 'lime'), ('WRITING', 'nib', 'double', 'violet'), ('SPACE', 'rocket', 'solid', 'saffron')]

def escapes(cx, cy, dests, ks, R0, n, **kw):
    out = []
    ths = kw.pop('ths', None)
    for j, ((lab, ic, st, col), k, d) in enumerate(zip(dests, ks, kw.pop('pos'))):
        th = ths[j] if ths else math.degrees(math.atan2(cy-d[1]-0.0, (d[0]-cx)*1.25))
        out.append(dict(k=k, th=th, dest=d, style=st, col=P[col], icon=ic, label=lab, **kw))
    return out

def icons_only(es, sw):
    return group('DESTINATIONS', [glyph(dict(e, label=''), sw) for e in es])

def kv():
    W, H = 3840, 2160; cx, cy, R0, n, sw = 2450, 1070, 700, 28, 10.5
    pos = [(3460, 300+i*262) for i in range(7)]
    es = escapes(cx, cy, DEST, [27, 22, 26, 23, 28, 24, 27], R0, n, pos=pos, ths=[64, 42, 21, 1, -19, -40, -61], iconr=62, lsize=44, lgap=30)
    fr, tl, ic = fingerprint(cx, cy, R0, n, sw, es)
    hs = 236
    h = headline(220, 600, HL, hs, hs*0.95)
    sub, y = para('SUBHEAD', SUB, 224, 1200, 1340, 66, SB, P['lav'], 1.22)
    body, y = para('BODY COPY', BODY, 224, y+118, 1300, 46, R, P['mist'], 1.42)
    c, _ = cta(224, y+110, 128, 'Start with you', 58)
    pts = ['Personalised learning', 'Subject mentors', 'Career guidance', 'Classes 8–12']; x = 224; row = []
    for i, t in enumerate(pts):
        if i: row.append(path('dot', ell(x+22, 1998-13, 7), P['saffron'])); x += 50
        row.append(text(t, t, x, 1998, 40, M, P['lav'])); x += tw(t, M, 40)+28
    return dict(name='UDAANC_Master_KV', w=W, h=H, kids=[bg(W, H), group('ARTWORK', [fr, tl, ic]), h, sub, body, c, group('PROOF POINTS', row), logo(224, 150, 118)])

def post():
    W = H = 1080; cx, cy, R0, n, sw = 700, 690, 262, 22, 4.6
    dd = [DEST[0], DEST[1], DEST[3], DEST[4], DEST[6]]
    pos = [(1012, 430), (1022, 560), (1022, 690), (1022, 820), (1012, 950)]
    es = escapes(cx, cy, dd, [21, 18, 22, 19, 21], R0, n, pos=pos, ths=[56, 28, 2, -26, -52], iconr=26, lsize=0)
    fr, tl, ic = fingerprint(cx, cy, R0, n, sw, es)
    h = headline(60, 210, [('The future is not', XB, P['white']), ('one-size-fits-all.', XB, P['saffron'])], 88, 90)
    sub = text('SUBHEAD', 'No two fingerprints' + CR + 'match. No two' + CR + 'futures should' + CR + 'either.', 62, 470, 34, SB, P['lav'], lead=43)
    c, _ = cta(62, 950, 70, 'Start with you', 31)
    return dict(name='UDAANC_Instagram_Post_1080x1080', w=W, h=H, kids=[bg(W, H), group('ARTWORK', [fr, tl, icons_only(es, sw)]), h, sub, c, logo(62, 44, 62)])

def story():
    W, H = 1080, 1920; cx, cy, R0, n, sw = 540, 1030, 300, 22, 5.2
    dd = [DEST[0], DEST[1], DEST[2], DEST[3], DEST[4], DEST[5]]
    pos = [(110, 720), (970, 720), (90, 1040), (990, 1040), (120, 1330), (960, 1330)]
    es = []
    for (lab, icn, st, col), k, d, th in zip(dd, [21, 20, 18, 19, 20, 21], pos, [128, 52, 178, 2, -142, -38]):
        es.append(dict(k=k, th=th, dest=d, style=st, col=P[col], icon=icn, label=lab, iconr=32, lsize=0))
    fr, tl, ic = fingerprint(cx, cy, R0, n, sw, es)
    h = headline(84, 440, [('The future is not', XB, P['white']), ('one-size-', XB, P['saffron']), ('fits-all.', XB, P['saffron'])], 112, 106)
    sub = text('SUBHEAD', 'No two fingerprints match.' + CR + 'No two futures should either.', 86, 1446, 38, SB, P['lav'], lead=48)
    c, _ = cta(86, 1500, 80, 'Start with you', 36)
    return dict(name='UDAANC_Instagram_Story_1080x1920', w=W, h=H, kids=[bg(W, H), group('ARTWORK', [fr, tl, icons_only(es, sw)]), h, sub, c, logo(86, 262, 72)])

def banner():
    W, H = 1200, 628; cx, cy, R0, n, sw = 820, 300, 205, 20, 3.8
    dd = [DEST[0], DEST[1], DEST[3], DEST[4], DEST[6]]
    pos = [(1128, 100+i*104) for i in range(5)]
    es = escapes(cx, cy, dd, [19, 16, 20, 17, 19], R0, n, pos=pos, ths=[56, 28, 2, -26, -52], iconr=22, lsize=0)
    fr, tl, ic = fingerprint(cx, cy, R0, n, sw, es)
    h = headline(56, 196, HL, 68, 66)
    sub = text('SUBHEAD', 'No two fingerprints match.' + CR + 'No two futures should either.', 58, 396, 22, SB, P['lav'], lead=29)
    c, _ = cta(58, 498, 56, 'Start with you', 25)
    return dict(name='UDAANC_Digital_Banner_1200x628', w=W, h=H, kids=[bg(W, H), group('ARTWORK', [fr, tl, icons_only(es, sw)]), h, sub, c, logo(58, 40, 52)])

ALL = lambda: [kv(), post(), story(), banner()]
if __name__ == '__main__':
    import fp2
    fingerprint = fp2.fingerprint
    from svg import write
    for s in ALL():
        if len(sys.argv) > 1 and not any(a in s['name'] for a in sys.argv[1:]): continue
        json.dump(s, open(f'build/{s["name"]}.json', 'w')); write(s, f'build/{s["name"]}.svg')
