"""Geometry + primitives for the Option E system. Scene = tree of group/path/text/image dicts."""
import math, random
from fontTools.ttLib import TTFont
C = dict(paper='#FFE6E1', paper2='#FFD3CE', rose='#F23D6D', ink='#15123F', blue='#2A2BE2', mari='#FFB21E', mari2='#FFCB5C',
         orange='#FF6B35', green='#12A66A', green2='#3CC98D', teal='#14B8C4', lilac='#B59CFF', white='#FFFFFF', wood='#FFD9AE', sky='#CFF1F4')
K = 0.5522847498

# ---- path primitives. point = (x, y, leftx, lefty, rightx, righty)
def poly(pts, closed=True):
    return dict(c=closed, p=[(x, y, x, y, x, y) for x, y in pts])
def rect(x, y, w, h, r=0):
    if r <= 0:
        return poly([(x, y), (x+w, y), (x+w, y+h), (x, y+h)])
    r = min(r, w/2, h/2); k = r*(1-K)
    return dict(c=True, p=[(x+r, y, x+k, y, x+r, y), (x+w-r, y, x+w-r, y, x+w-k, y),
        (x+w, y+r, x+w, y+k, x+w, y+r), (x+w, y+h-r, x+w, y+h-r, x+w, y+h-k),
        (x+w-r, y+h, x+w-k, y+h, x+w-r, y+h), (x+r, y+h, x+r, y+h, x+k, y+h),
        (x, y+h-r, x, y+h-k, x, y+h-r), (x, y+r, x, y+r, x, y+k)])
def ell(cx, cy, rx, ry=None):
    ry = rx if ry is None else ry; a = rx*K; b = ry*K
    return dict(c=True, p=[(cx, cy-ry, cx-a, cy-ry, cx+a, cy-ry), (cx+rx, cy, cx+rx, cy-b, cx+rx, cy+b),
        (cx, cy+ry, cx+a, cy+ry, cx-a, cy+ry), (cx-rx, cy, cx-rx, cy+b, cx-rx, cy-b)])
def bez(pts, closed=True):
    """pts: (x,y,lx,ly,rx,ry)"""
    return dict(c=closed, p=[tuple(map(float, p)) for p in pts])
def smooth(pts, closed=False, t=1/6):
    n = len(pts); P = []
    for i, (x, y) in enumerate(pts):
        a = pts[i-1] if (i > 0 or closed) else pts[i]
        b = pts[(i+1) % n] if (i < n-1 or closed) else pts[i]
        dx, dy = (b[0]-a[0])*t, (b[1]-a[1])*t
        P.append((x, y, x-dx, y-dy, x+dx, y+dy))
    return dict(c=closed, p=P)
def xf(sub, f):
    return dict(c=sub['c'], p=[(*f(p[0], p[1]), *f(p[2], p[3]), *f(p[4], p[5])) for p in sub['p']])
def path(name, subs, fill=None, stroke=None, sw=0, cap='round', op=1):
    return dict(t='path', name=name, subs=subs if isinstance(subs, list) else [subs], fill=C.get(fill, fill), stroke=C.get(stroke, stroke), sw=sw, cap=cap, op=op)
def group(name, kids):
    return dict(t='group', name=name, kids=[k for k in kids if k])
def text(name, s, x, y, size, font, color, track=0, lead=None, just='l'):
    return dict(t='text', name=name, s=s, x=x, y=y, size=size, font=font, color=C.get(color, color), track=track, lead=lead or size*1.2, just=just)
def image(name, file, x, y, w, h, clip=None, src=None):
    return dict(t='image', name=name, file=file, x=x, y=y, w=w, h=h, clip=clip, src=src)
def tx(el, f, s):
    el = dict(el)
    if el['t'] == 'group':
        el['kids'] = [tx(k, f, s) for k in el['kids']]
    elif el['t'] == 'path':
        el['subs'] = [xf(q, f) for q in el['subs']]; el['sw'] = el['sw']*s
    return el
_F = {}
def tw(s, font, size, track=0):
    if font not in _F:
        f = TTFont(__import__('os').path.dirname(__file__)+f'/fonts/static/{font}.ttf'); _F[font] = (f['hmtx'], f.getBestCmap(), f['head'].unitsPerEm)
    h, m, u = _F[font]
    return sum(h[m[ord(c)]][0] for c in s)/u*size + track/1000*size*len(s)

# ---- feathers. Local coords: base (0,0) -> tip (1000,0), half-width ~70
def f_pencil():
    return [path('body', rect(0, -62, 830, 124), 'mari'), path('facet', rect(0, -22, 830, 44), 'mari2'),
            path('wood', poly([(830, -62), (985, 0), (830, 62)]), 'wood'), path('lead', poly([(925, -24), (985, 0), (925, 24)]), 'ink'),
            path('band', [rect(330, -62, 34, 124), rect(385, -62, 16, 124)], 'rose')]
def f_piano():
    k = [rect(i*119+112, -72, 7, 144) for i in range(7)]
    b = [rect(x, -72, 62, 86) for x in (84, 203, 441, 560, 679)]
    return [path('keys', rect(0, -72, 945, 144, 14), 'white'), path('gaps', k, 'ink'), path('black keys', b, 'ink')]
def f_leaf():
    top = bez([(0, 0, 0, 0, 120, -110), (600, -112, 390, -140, 800, -86), (1000, 0, 930, -40, 1000, 0)])
    bot = bez([(0, 0, 0, 0, 120, 110), (600, 112, 390, 140, 800, 86), (1000, 0, 930, 40, 1000, 0)])
    v = []
    for x, h in ((200, 62), (330, 78), (460, 80), (590, 72), (720, 54)):
        v += [poly([(x, 0), (x+h*1.1, -h)], False), poly([(x, 0), (x+h*1.1, h)], False)]
    return [path('leaf upper', top, 'green2'), path('leaf lower', bot, 'green'), path('veins', v+[poly([(0, 0), (950, 0)], False)], None, 'paper', 9)]
def f_film():
    cols = ['teal', 'mari', 'rose', 'green2', 'lilac', 'orange']
    sp = [rect(22+i*61, s, 28, 15) for i in range(15) for s in (-67, 52)]
    return [path('strip', rect(0, -76, 950, 152, 6), 'ink')] + [path(f'frame {i+1}', rect(40+i*152, -42, 122, 84), c) for i, c in enumerate(cols)] + [path('perforations', sp, 'paper')]
def f_brush():
    return [path('handle', bez([(0, -34, 0, -34, 0, -34), (560, -46, 300, -66, 560, -46), (560, 46, 560, 46, 300, 66), (0, 34, 0, 34, 0, 34)]), 'rose'),
            path('bristles', bez([(680, -62, 680, -62, 790, -104), (1000, 14, 900, -60, 1000, 14), (680, 62, 820, 100, 680, 62)]), 'ink'),
            path('paint tip', bez([(842, -66, 842, -66, 910, -40), (1000, 14, 965, -8, 930, 48), (838, 66, 890, 64, 806, 20)]), 'teal'),
            path('ferrule', poly([(556, -48), (694, -64), (694, 64), (556, 48)]), 'mari'), path('ferrule lines', [rect(600, -53, 9, 106), rect(634, -57, 9, 114)], 'ink')]
def f_tape():
    n = 36; A = 34; f = lambda x: A*math.sin(x/1000*math.pi*3.2)
    up = [(i*960/n, f(i*960/n)-56) for i in range(n+1)]; dn = [(i*960/n, f(i*960/n)+56) for i in range(n+1)]
    t = [poly([(x, f(x)-56), (x, f(x)-56+(62 if j % 4 == 0 else 30))], False) for j, x in enumerate(range(40, 930, 34))]
    return [path('tape', dict(c=True, p=smooth(up)['p']+smooth(dn[::-1])['p']), 'orange'), path('ticks', t, None, 'white', 8, 'butt'), path('metal end', rect(940, f(960)-60, 46, 120, 6), 'ink')]
def f_pixel():
    h = [(3, 0)]*9+[(3, 0), (3, 0), (2, 0), (3, 0), (2, 1), (2, 0), (1, 1), (1, 1)]
    S = 58; g = {'blue': [], 'teal': [], 'lilac': []}; R = random.Random(4)
    for i, (n, o) in enumerate(h):
        for j in range(n):
            g[R.choice(['blue', 'blue', 'teal', 'lilac'])].append(rect(i*S, (j+o)*S-1.5*S, S-5, S-5))
    return [path(k+' pixels', v, k) for k, v in g.items() if v]
def f_bat():
    F = lambda s: xf(s, lambda x, y: (1000-x, y))
    k = [path('blade', bez([(370, -26, 370, -26, 400, -30), (450, -76, 415, -76, 450, -76), (1000, -76, 1000, -76, 1000, -76), (1000, 76, 1000, 76, 1000, 76),
                            (450, 76, 450, 76, 415, 76), (370, 26, 400, 30, 370, 26)]), 'mari2'),
         path('blade shade', bez([(430, 22, 430, 22, 430, 22), (1000, 22, 1000, 22, 1000, 22), (1000, 76, 1000, 76, 1000, 76), (450, 76, 450, 76, 425, 76), (412, 60, 416, 70, 410, 40)]), 'mari'),
         path('sticker', poly([(500, -76), (590, -76), (560, 76), (470, 76)]), 'rose'), path('sticker 2', poly([(612, -76), (636, -76), (606, 76), (582, 76)]), 'blue'),
         path('handle', rect(10, -28, 385, 56, 12), 'ink'), path('grip', [poly([(x, -28), (x+26, 28)], False) for x in range(34, 360, 48)], None, 'rose', 9)]
    for e in k: e['subs'] = [F(s) for s in e['subs']]
    return k
def f_tube():
    return [path('glass', rect(0, -66, 980, 132, 66), 'sky'),
            path('liquid', bez([(390, -66, 420, -30, 390, -66), (914, -66, 914, -66, 950, -66), (980, 0, 980, -36, 980, 36), (914, 66, 950, 66, 914, 66), (390, 66, 390, 66, 350, 30)]), 'teal'),
            path('bubbles', [ell(520, 18, 24), ell(640, -22, 16), ell(700, 26, 11), ell(810, -6, 20), ell(300, -12, 14)], 'white'),
            path('shine', rect(60, -46, 820, 12, 6), 'white'), path('graduations', [rect(x, 30, 12, 36) for x in (440, 560, 680, 800)], 'ink')]
def f_dna():
    n = 48; A = 64; f = lambda x, s: s*A*math.sin(x/960*math.pi*3)
    a = smooth([(i*960/n, f(i*960/n, 1)) for i in range(n+1)]); b = smooth([(i*960/n, f(i*960/n, -1)) for i in range(n+1)])
    r = [poly([(x, f(x, 1)), (x, f(x, -1))], False) for x in range(45, 950, 48) if abs(f(x, 1)) > 14]
    return [path('rungs', r, None, 'lilac', 16), path('strand A', a, None, 'rose', 30), path('strand B', b, None, 'blue', 30)]
def f_sound():
    H = [40, 70, 110, 60, 130, 160, 90, 120, 164, 130, 84, 140, 160, 110, 150, 96, 120, 70, 100, 54, 40]
    return [path('bars', [rect(i*47, -h/2, 30, h, 15) for i, h in enumerate(H)], 'orange')]
def f_ruler():
    t = [rect(30+i*31, -68, 8, (74 if i % 5 == 0 else 40)) for i in range(28)]
    return [path('ruler', rect(0, -68, 960, 136, 10), 'green2'), path('ticks', t, 'ink'), path('hole', ell(915, 30, 20), 'paper')]
FE = dict(pencil=f_pencil, piano=f_piano, leaf=f_leaf, film=f_film, brush=f_brush, tape=f_tape, pixels=f_pixel, bat=f_bat, testtube=f_tube, dna=f_dna, sound=f_sound, ruler=f_ruler)
FN = dict(pencil='Pencil (writing + design)', piano='Piano (music)', leaf='Leaf (environment)', film='Film (cinema)', brush='Brush (art)', tape='Tape (fashion)',
          pixels='Pixels (code + games)', bat='Bat (sport)', testtube='Test tube (science)', dna='DNA (medicine)', sound='Sound (audio)', ruler='Ruler (architecture)')
def feather(key, bx, by, ang, L, mirror=False, ws=1):
    s = L/1000; a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); m = -1 if mirror else 1
    def f(x, y):
        X = x*s; Y = y*s*ws
        return (bx+m*(X*ca+Y*sa), by-X*sa+Y*ca)
    return group('Feather / '+FN[key], [tx(e, f, s) for e in FE[key]()])
