"""Version C presentation (1920x1080 slides) as scenes."""
import json, sys, math
import fp, fp2
from fp import *
from fp2 import fingerprint
from geo import image
from PIL import Image
fp.fingerprint = fingerprint
W, H = 1920, 1080

def slide(name, kids): return dict(name=name, w=W, h=H, kids=[bg(W, H)]+kids)
def title(s): return text('TITLE', s, 84, 120, 60, XB, P['white'], track=-15)
def tile(x, y, w, h, c=None): return path('tile', rect(x, y, w, h, 22), c or P['night2'])
def lab(s, x, y, c=None): return text('label', s, x, y, 22, SB, c or P['saffron'], track=120)

def cover():
    cx, cy = 1390, 560
    es = escapes(cx, cy, DEST, [23, 19, 24, 20, 22, 21, 23], 420, 24, pos=[(1830, 150+i*130) for i in range(7)], ths=[64, 42, 21, 1, -19, -40, -61], iconr=30, lsize=0)
    fr, tl, ic = fingerprint(cx, cy, 420, 24, 6.5, es)
    return slide('01_Cover', [group('ARTWORK', [fr, tl, icons_only(es, 6.5)]), logo(84, 110, 92),
        text('concept', 'One of a Kind', 84, 470, 128, XB, P['saffron'], track=-20),
        text('campaign', 'The future is not' + CR + 'one-size-fits-all.', 88, 570, 50, B, P['white'], lead=60),
        text('meta', 'Campaign direction C for Udaan Learning' + CR + 'Art Director assignment, Emporiom Digital', 88, 760, 28, M, P['lav'], lead=40)])

def ph(name, file, cx, cy, rx, ry):
    w, h = Image.open(file).size; s = max(2*rx/w, 2*ry/h)*1.02
    return image(name, file, cx-w*s/2, cy-h*s/2+ry*0.15, w*s, h*s, ell(cx, cy, rx, ry))

def identity():
    k = [title('Visual identity and moodboard'), text('sub', 'One print. Many paths.', 1836, 120, 32, SB, P['saffron'], just='r')]
    # palette
    x, y, w, h = 84, 160, 560, 410; g = [tile(x, y, w, h), lab('COLOUR', x+28, y+50)]
    sw = [('night', 'Night', '#10133A'), ('ridge', 'Ridge', '#4E51A6'), ('lav', 'Lavender', '#C9C7FF'), ('saffron', 'Saffron', '#FFB000'),
          ('coral', 'Coral', '#FF5C5C'), ('mint', 'Mint', '#22D3A6'), ('sky', 'Sky', '#4CC3FF'), ('pink', 'Pink', '#FF7AC6')]
    for i, (c, n, hx) in enumerate(sw):
        cx_, yy = x+28+(i % 2)*262, y+76+(i//2)*66
        g += [path(n, ell(cx_+26, yy+26, 26), P[c], P['lav'] if c == 'night' else None, 2 if c == 'night' else 0), text('name', n, cx_+66, yy+22, 22, SB, P['white']), text('hex', hx, cx_+66, yy+48, 20, R, P['lav'])]
    g.append(para('t', 'Night and ridge-blue carry most of the layout. Bright colours belong to the paths only.', x+28, y+362, w-56, 19, R, P['mist'])[0])
    k.append(group('PALETTE', g))
    # type
    x, y, w, h = 668, 160, 560, 410; g = [tile(x, y, w, h), lab('TYPE: BRICOLAGE GROTESQUE', x+28, y+50)]
    g += [text('Aa', 'Aa', x+28, y+210, 150, XB, P['white'], track=-20), text('spec1', 'ExtraBold for headlines', x+250, y+128, 24, XB, P['saffron']),
          text('spec2', 'SemiBold for subheads', x+250, y+166, 24, SB, P['white']), text('spec3', 'Regular for body copy', x+250, y+204, 24, R, P['white']),
          text('spec4', 'SEMIBOLD CAPS FOR LABELS', x+250, y+242, 18, SB, P['lav'], track=120)]
    g.append(para('t', 'A grotesque with ink traps and a slightly hand-made edge: confident for parents, not corporate for students. Line two of every headline is saffron.', x+28, y+300, w-56, 20, R, P['mist'])[0])
    k.append(group('TYPOGRAPHY', g))
    # graphic language: line styles
    x, y, w, h = 1252, 160, 584, 410; g = [tile(x, y, w, h), lab('GRAPHIC LANGUAGE', x+28, y+50)]
    styles = list(zip(DEST, range(7)))
    for (lab_, ic, st, col), i in styles:
        yy = y+92+i*38; e = dict(style=st, col=P[col], label=lab_, icon=ic, dest=(x+330, yy), iconr=15)
        g.append(fp.tail((x+40, yy), 0, e, 4)); g.append(glyph(dict(e, label=''), 4))
        g.append(text('name', f'{st} → {lab_.title()}', x+366, yy+7, 19, M, P['white']))
    g.append(para('t', 'Ridges are thin, even and lavender-blue. A path leaves the print in its own style and ends at a ringed icon.', x+28, y+362, w-56, 19, R, P['mist'])[0])
    k.append(group('GRAPHIC LANGUAGE', g))
    # image treatment
    x, y, w, h = 84, 594, 1144, 400; g = [tile(x, y, w, h), lab('IMAGE TREATMENT', x+28, y+50)]
    for i, (f, c) in enumerate([('ph/hero.jpg', 'saffron'), ('ph/boyGlasses.jpg', 'sky'), ('ph/girlRed.jpg', 'pink')]):
        cx_, cy_ = x+140+i*250, y+222
        g.append(ph(f'Photo {i+1}', f, cx_, cy_, 92, 118))
        g += [path('ridge frame', [ell(cx_, cy_, 92+12*j, 118+12*j) for j in (1, 2)], None, P['ridge'], 4), path('accent', smooth([(cx_+(92+24)*math.cos(math.radians(a)), cy_-(118+24)*math.sin(math.radians(a))) for a in range(10, 80, 5)], False, 1/6), None, P[c], 5)]
    g.append(para('t', 'Illustration leads. When photography is used, it is real students in natural light, cropped close inside the oval of their print, with ridge lines around them. Colour stays natural; the night background keeps it calm.', x+800, y+110, 316, 21, R, P['mist'])[0])
    k.append(group('IMAGE TREATMENT', g))
    # mood
    x, y, w, h = 1252, 594, 584, 400; g = [tile(x, y, w, h, P['saffron']), lab('MOOD AND PERSONALITY', x+28, y+50, P['night'])]
    for i, (a, b) in enumerate([('Personal', 'not generic'), ('Curious', 'not anxious'), ('Confident', 'not loud'), ('Bright', 'not childish'), ('Calm', 'not corporate')]):
        yy = y+112+i*54
        g += [text('word', a, x+28, yy, 40, XB, P['night'], track=-10), text('contrast', b, x+w-28, yy, 22, M, P['night'], just='r')]
    k.append(group('MOOD', g))
    return slide('02_Visual_Identity_Moodboard', k)

def kvslide():
    return slide('03_Master_KV', [image('Master KV (edit in UDAANC_Master_KV.ai or .psd)', 'build/final/UDAANC_Master_KV.png', 0, 0, W, H)])

def adapt():
    img = lambda n, x, y, w, h: image(n, f'build/final/{n}.png', x, y, w, h)
    fr_ = lambda x, y, w, h: path('frame', rect(x-2, y-2, w+4, h+4, 6), None, P['ridge'], 3)
    k = [title('Digital adaptations'), fr_(84, 180, 600, 600), fr_(724, 180, 640, 335), fr_(1404, 84, 432, 768), img('UDAANC_Instagram_Post_1080x1080', 84, 180, 600, 600), img('UDAANC_Digital_Banner_1200x628', 724, 180, 640, 335), img('UDAANC_Instagram_Story_1080x1920', 1404, 84, 432, 768)]
    for n, s, t, x, y, w in [('Post', 'Instagram post, 1080 × 1080', 'Headline sits in two lines on top; five paths run to the right edge.', 84, 830, 600),
                             ('Banner', 'Digital banner, 1200 × 628', 'Closest to the master: print on the right, five paths, short copy.', 724, 560, 640),
                             ('Story', 'Instagram story, 1080 × 1920', 'Paths split to both sides; copy and CTA stay inside the safe area.', 1404, 896, 432)]:
        k.append(group('CAPTION '+n, [text('h', s, x, y, 26, B, P['white']), para('t', t, x, y+36, w, 22, R, P['mist'])[0]]))
    k.append(group('SYSTEM NOTE', [path('rule', rect(724, 640, 640, 2), P['ridge']), text('h1', 'What stays', 724, 690, 26, B, P['saffron']),
        para('t1', 'Night background, logo top-left, two-colour headline, fingerprint built by the same generator, ringed icons, saffron CTA.', 724, 726, 620, 22, R, P['mist'])[0],
        text('h2', 'What moves', 724, 830, 26, B, P['saffron']),
        para('t2', 'How many paths (5 to 7), which futures, and which way they run: right in landscape, both sides in portrait.', 724, 866, 620, 22, R, P['mist'])[0]]))
    return slide('04_Adaptations', k)

def qa(x, y, w, q, items, size=26):
    g = [text('question', q, x, y, 38, XB, P['saffron'], track=-10)]; yy = y+58
    for a, b in items:
        g.append(text('lead-in', a, x, yy, size, B, P['white'])); yy += size*1.36
        t, yy = para('answer', b, x, yy, w, size, R, P['mist']); g.append(t); yy += size*1.36+18
    return group(q, g)

def mini(x, y):
    es = escapes(x, y, DEST[:3], [17, 15, 18], 150, 18, pos=[(x+300, y-90), (x+320, y), (x+300, y+90)], ths=[40, 2, -36], iconr=16, lsize=0)
    fr, tl, ic = fingerprint(x, y, 150, 18, 3, es)
    return group('ARTWORK', [fr, tl, icons_only(es, 3)])

def rat1():
    return slide('05_Rationale_1', [title('Art director’s perspective'),
        qa(84, 230, 820, 'Why this direction?', [
            ('One symbol everyone already knows.', 'A fingerprint is the simplest proof that no two people are the same. Students and parents read it instantly, with no explanation and in any language.'),
            ('The print is the student; the ridges are their paths.', 'Seven ridges break away and become seven futures. Each path is drawn in its own line style, so even the paths are not one-size-fits-all.'),
            ('Illustration, not stock.', 'Edtech advertising is full of smiling stock students. A graphic, ownable mark stands apart and stays consistent at every size.')]),
        qa(1010, 230, 820, 'How does it speak to students and parents?', [
            ('Students see identity, not marks.', 'Bright lines on a night background feel closer to the apps and games they use than to a coaching-centre hoarding.'),
            ('Parents see method.', 'A fingerprint also means evidence. It suggests Udaan looks closely at each child before suggesting a path, which is what personalised learning and career guidance promise. The copy names Classes 8–12, mentors and guidance.'),
            ('One line for both.', '“Start with you” invites the student and reassures the parent.')])])

def rat2():
    return slide('06_Rationale_2', [title('Art director’s perspective'),
        qa(84, 230, 820, 'How would a team stay consistent?', [
            ('Lock the core.', 'Logo, night background, Bricolage Grotesque, saffron second headline line, saffron CTA.'),
            ('Generate the print, never redraw it.', 'One generator file sets ridge spacing, line weight and gaps for any format, so every designer gets the same fingerprint.'),
            ('Flex with rules.', 'Five to seven paths. Every path ends in a ringed icon of the same size, and no path crosses copy.'),
            ('Ship a kit.', 'Global swatches, named layers and templates for each format.')]),
        qa(1010, 230, 820, 'What would I explore on a live project?', [
            ('Every student’s own print.', 'An onboarding quiz that draws a personal print and paths, shareable as a story and useful as a lead.'),
            ('Motion.', 'Ridges draw on, then paths peel away in time to music.'),
            ('Real voices.', 'Short films of students explaining the path they chose.'),
            ('Indian languages.', 'Bricolage Grotesque is Latin-only, so Hindi and regional editions need a matched Devanagari or regional typeface, tested early.')]),
        group('FOOTNOTE', [text('note', 'Illustration-led: no stock photography is used in the KV or adaptations.', 84, 1030, 20, R, P['lav'])])])

SL = lambda: [cover(), identity(), kvslide(), adapt(), rat1(), rat2()]
if __name__ == '__main__':
    from svg import write
    for s in SL():
        if len(sys.argv) > 1 and s['name'] not in sys.argv[1:]: continue
        json.dump(s, open(f'build/{s["name"]}.json', 'w')); write(s, f'build/{s["name"]}.svg')
