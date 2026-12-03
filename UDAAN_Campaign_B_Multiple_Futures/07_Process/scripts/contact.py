"""python contact.py out.jpg q1 q2 ... -> numbered contact sheet; ids saved to out.jpg.json (key = 'q:index')"""
import re, sys, os, html, json, urllib.request, time
from PIL import Image, ImageDraw, ImageFont
out, qs = sys.argv[1], sys.argv[2:]
F = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 15)
rows = []
for q in qs:
    t = open(f'ph/{q}.html', encoding='utf8', errors='ignore').read(); seen = set(); items = []
    for m in re.finditer(r'<img[^>]+>', t):
        tag = m.group(0); u = re.search(r'https://images\.unsplash\.com/(photo-[0-9]+-[0-9a-f]+)', tag)
        if not u or u.group(1) in seen: continue
        seen.add(u.group(1)); a = re.search(r'alt="([^"]*)"', tag); items.append((u.group(1), html.unescape(a.group(1)) if a else ''))
    rows.append((q, items[:12]))
W, H = 170, 150
sheet = Image.new('RGB', (12*W+200, len(rows)*H), 'white'); d = ImageDraw.Draw(sheet); ids = {}
for r, (q, items) in enumerate(rows):
    d.text((4, r*H+60), q[:22], fill='black', font=F)
    for i, (p, a) in enumerate(items):
        fn = f'ph/t_{p}.jpg'
        if not os.path.exists(fn):
            try:
                rq = urllib.request.Request(f'https://images.unsplash.com/{p}?w=260&q=60&fm=jpg', headers={'User-Agent': 'Mozilla/5.0'})
                open(fn, 'wb').write(urllib.request.urlopen(rq, timeout=20).read())
            except Exception as e: print(p, e); continue
        im = Image.open(fn).convert('RGB'); im.thumbnail((W-6, H-24)); x, y = 200+i*W, r*H
        sheet.paste(im, (x+3, y+3)); d.text((x+3, y+H-20), str(i), fill='red', font=F); ids[f'{q}:{i}'] = (p, a)
sheet.save(out, quality=82); json.dump(ids, open(out+'.json', 'w'), indent=0); print(out, sheet.size)
