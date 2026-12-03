"""Confirm photographer credits from each photo's own Unsplash page."""
import json, re, glob, html, urllib.request, time
c = json.load(open('ph/credits.json'))
USE = ['hero_c', 'boy_a', 'story', 'astro_c', 'paint', 'camera', 'basket', 'laptop', 'drone', 'peak',
       'm_hiker', 'm_curves', 'm_sketch', 'm_hoop', 'm_code', 'm_paint', 'm_books', 'astro_b']
pages = {f: open(f, encoding='utf8', errors='ignore').read() for f in glob.glob('ph/*.html')}
out = {}
for k in USE:
    pid = c[k]['id']; slug = None
    for t in pages.values():
        pos = t.find(pid+'?ixid')
        if pos < 0: pos = t.find(pid)
        if pos < 0: continue
        ids = re.findall(r'\\?"id\\?":\\?"([A-Za-z0-9_-]*?([A-Za-z0-9_-]{11}))\\?"', t[max(0, pos-2500):pos])
        if ids: slug = ids[-1][1]; break
    if not slug: out[k] = dict(id=pid, name=None); print(k, 'no slug'); continue
    rq = urllib.request.Request('https://unsplash.com/photos/'+slug, headers={'User-Agent': 'Mozilla/5.0'})
    try: t = urllib.request.urlopen(rq, timeout=30).read().decode('utf8', 'ignore'); time.sleep(.5)
    except Exception as e: out[k] = dict(id=pid, slug=slug, name=None, error=str(e)); print(k, slug, 'ERR', e); continue
    img_ok = pid in t
    m = re.search(r'"creator":\{"@type":"Person","name":"([^"]+)"', t) or re.search(r'photo by ([^"–]+?) on Unsplash', t) or re.search(r' by ([^"(]+?) \(@', t)
    lic = 'Unsplash+' if 'plus.unsplash.com' in t[:3000] or '"premium":true' in t else 'Unsplash License'
    out[k] = dict(id=pid, page='https://unsplash.com/photos/'+slug, name=html.unescape(m.group(1)).strip() if m else None, matches_image=img_ok, licence=lic)
    print(k, out[k]['name'], img_ok, slug)
json.dump(out, open('ph/credits_confirmed.json', 'w'), indent=1)
