"""Fast Edge preview of a scene (iteration only; finals come from Illustrator/Photoshop)."""
import os, subprocess, html, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
ROOT = os.path.dirname(HERE)          # scratchpad; image paths are relative to it
def d(subs):
    o = []
    for s in subs:
        p = s['p']; o.append(f'M{p[0][0]:.2f} {p[0][1]:.2f}')
        seq = list(zip(p, p[1:]))+([(p[-1], p[0])] if s['c'] else [])
        for a, b in seq: o.append(f'C{a[4]:.2f} {a[5]:.2f} {b[2]:.2f} {b[3]:.2f} {b[0]:.2f} {b[1]:.2f}')
        if s['c']: o.append('Z')
    return ''.join(o)
_n = [0]
def nid(): _n[0] += 1; return _n[0]
def el(e, defs):
    if e['t'] == 'group': return '<g>'+''.join(el(k, defs) for k in e['kids'])+'</g>'
    if e['t'] == 'path':
        fill = e['fill'] or 'none'
        if e.get('grad'):
            i = nid(); g = e['grad']; import math
            a = math.radians(g['angle']); x1, y1, x2, y2 = .5-.5*math.cos(a), .5-.5*math.sin(a), .5+.5*math.cos(a), .5+.5*math.sin(a)
            defs.append(f'<linearGradient id="g{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'+''.join(f'<stop offset="{p}" stop-color="{c}"/>' for p, c in g['stops'])+'</linearGradient>')
            fill = f'url(#g{i})'
        flt = ''
        if e.get('blur'):
            i = nid(); defs.append(f'<filter id="f{i}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{e["blur"]/2}"/></filter>'); flt = f' filter="url(#f{i})"'
        st = f' stroke="{e["stroke"]}" stroke-width="{e["sw"]:.2f}" stroke-linecap="{e["cap"]}" stroke-linejoin="round"' if e['stroke'] else ''
        return f'<path d="{d(e["subs"])}" fill="{fill}"{st} opacity="{e["op"]}"{flt}/>'
    if e['t'] == 'text':
        an = dict(l='start', c='middle', r='end')[e['just']]
        tr = f' transform="rotate({e["rot"]} {e["pivot"][0]:.1f} {e["pivot"][1]:.1f})"' if e.get('rot') else ''
        return f'<g{tr}>'+''.join(f'<text x="{e["x"]:.1f}" y="{e["y"]+i*e["lead"]:.1f}" font-family="{e["font"]}" font-size="{e["size"]:.1f}" letter-spacing="{e["track"]/1000*e["size"]:.2f}" fill="{e["color"]}" text-anchor="{an}">{html.escape(l)}</text>' for i, l in enumerate(e['s'].split(chr(13))))+'</g>'
    if e['t'] == 'image':
        img = f'<image href="file:///{ROOT}/{e["file"]}" x="{e["x"]:.1f}" y="{e["y"]:.1f}" width="{e["w"]:.1f}" height="{e["h"]:.1f}" preserveAspectRatio="none"/>'
        if e['clip']:
            i = nid(); defs.append(f'<clipPath id="c{i}"><path d="{d([e["clip"]])}"/></clipPath>'); return f'<g clip-path="url(#c{i})">{img}</g>'
        return img
def write(s, fn):
    ff = ''.join(f'@font-face{{font-family:"{f[:-4]}";src:url("file:///{HERE}/fonts/static/{f}")}}' for f in os.listdir(HERE+'/fonts/static'))
    defs = []; body = ''.join(el(k, defs) for k in s['kids'])
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{s["w"]}" height="{s["h"]}" viewBox="0 0 {s["w"]} {s["h"]}"><defs>{"".join(defs)}</defs>{body}</svg>'
    h = fn[:-4]+'.html'
    open(h, 'w', encoding='utf8').write(f'<!doctype html><meta charset=utf8><style>{ff}*{{margin:0}}body{{overflow:hidden}}svg{{display:block}}</style>'+svg)
    edge = next(p for p in (r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Microsoft\Edge\Application\msedge.exe') if os.path.exists(p))
    out = os.path.abspath(fn[:-4]+'_preview.png')
    for attempt in range(3):
        prof = tempfile.mkdtemp(prefix='edgeprof_', dir=HERE)
        if os.path.exists(out): os.remove(out)
        pr = subprocess.Popen([edge, '--headless=new', '--disable-gpu', '--no-first-run', '--hide-scrollbars', '--allow-file-access-from-files', f'--user-data-dir={prof}', f'--window-size={s["w"]},{s["h"]}', '--timeout=8000', f'--screenshot={out}', 'file:///'+os.path.abspath(h).replace('\\', '/')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try: pr.wait(60)
        except subprocess.TimeoutExpired: subprocess.run(['taskkill', '/T', '/F', '/PID', str(pr.pid)], capture_output=True)
        shutil.rmtree(prof, ignore_errors=True)
        if os.path.exists(out): break
    print(os.path.basename(out), os.path.exists(out))
