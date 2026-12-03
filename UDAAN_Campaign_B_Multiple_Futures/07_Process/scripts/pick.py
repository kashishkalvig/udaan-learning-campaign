"""Download chosen photos (by contact-sheet key) at 2000px + credits."""
import json, re, html, urllib.request, os, sys
from PIL import Image
ids = {}
for f in ('cs1.jpg.json', 'cs2.jpg.json', 'cs3.jpg.json'): ids.update(json.load(open(f)))
SEL = {
 'hero_a': 'girl-looking-up-smiling:5', 'hero_b': 'girl-looking-up-smiling:1', 'hero_c': 'girl-looking-up-smiling:11', 'hero_d': 'teenage-girl-headphones-backpack:3',
 'boy_a': 'boy-headphones-looking-up:3', 'boy_b': 'boy-headphones-looking-up:8',
 'story': 'girl-backpack-mountain-sunset:3', 'astro_a': 'astronaut:9', 'astro_b': 'astronaut:6', 'astro_c': 'astronaut:11',
 'paint': 'girl-painting-canvas:8', 'camera': 'boy-holding-camera:0', 'basket': 'girl-basketball:6', 'laptop': 'teenager-laptop:2',
 'drone': 'drone-sky:7', 'peak': 'snowy-mountain-peak:0',
 'm_hiker': 'hiker-mountain-sunset:1', 'm_curves': 'abstract-orange-curves:1', 'm_sketch': 'sketchbook-drawing:10', 'm_hoop': 'basketball-hoop-sky:0',
 'm_code': 'laptop-code-purple:0', 'm_paint': 'colorful-paint-strokes:1', 'm_books': 'stack-of-books:5'}
cred = json.load(open('ph/credits.json')) if os.path.exists('ph/credits.json') else {}
for k, key in SEL.items():
    if sys.argv[1:] and k not in sys.argv[1:]: continue
    p, alt = ids[key]; q = key.split(':')[0]
    t = open(f'ph/{q}.html', encoding='utf8', errors='ignore').read(); pos = t.find(p); seg = t[pos:pos+15000]
    page = re.search(r'href="(?:https://unsplash.com)?/photos/([^"?/]+)"', t[max(0, pos-6000):pos+15000])
    user = re.search(r'href="/(@[\w.\-]+)"', seg); name = re.search(r'Go to ([^"]+?)(?:&#x27;|\')s profile', seg)
    fn = f'ph/{k}.jpg'
    if not os.path.exists(fn):
        rq = urllib.request.Request(f'https://images.unsplash.com/{p}?w=2000&q=88&fm=jpg', headers={'User-Agent': 'Mozilla/5.0'})
        open(fn, 'wb').write(urllib.request.urlopen(rq, timeout=60).read())
    cred[k] = dict(id=p, alt=alt, user=user.group(1) if user else None, name=html.unescape(name.group(1)) if name else None, size=Image.open(fn).size)
    print(k, cred[k])
json.dump(cred, open('ph/credits.json', 'w'), indent=1)
