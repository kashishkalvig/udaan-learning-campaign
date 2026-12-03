"""Fast SVG/Edge preview of a scene (design iteration only; finals come from Illustrator/Photoshop)."""
import os, subprocess, html, sys
ROOT = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
def d(subs):
    o = []
    for s in subs:
        p = s['p']; o.append(f'M{p[0][0]:.2f} {p[0][1]:.2f}')
        seq = list(zip(p, p[1:]))+([(p[-1], p[0])] if s['c'] else [])
        for a, b in seq: o.append(f'C{a[4]:.2f} {a[5]:.2f} {b[2]:.2f} {b[3]:.2f} {b[0]:.2f} {b[1]:.2f}')
        if s['c']: o.append('Z')
    return ''.join(o)
_n = 0
def el(e):
    global _n
    if e['t'] == 'group': return '<g>'+''.join(el(k) for k in e['kids'])+'</g>'
    if e['t'] == 'path':
        st = f' stroke="{e["stroke"]}" stroke-width="{e["sw"]:.2f}" stroke-linecap="{e["cap"]}" stroke-linejoin="round"' if e['stroke'] else ''
        return f'<path d="{d(e["subs"])}" fill="{e["fill"] or "none"}"{st} opacity="{e["op"]}"/>'
    if e['t'] == 'text':
        an = dict(l='start', c='middle', r='end')[e['just']]
        return ''.join(f'<text x="{e["x"]:.1f}" y="{e["y"]+i*e["lead"]:.1f}" font-family="{e["font"]}" font-size="{e["size"]:.1f}" letter-spacing="{e["track"]/1000*e["size"]:.2f}" fill="{e["color"]}" text-anchor="{an}">{html.escape(l)}</text>' for i, l in enumerate(e['s'].split('\r')))
    if e['t'] == 'image':
        c = ''
        if e['clip']:
            _n += 1; c = f' clip-path="url(#c{_n})"'
            return f'<clipPath id="c{_n}"><path d="{d([e["clip"]])}"/></clipPath><g{c}><image href="file:///{ROOT}/{e["file"]}" x="{e["x"]}" y="{e["y"]}" width="{e["w"]}" height="{e["h"]}" preserveAspectRatio="none"/></g>'
        return f'<image href="file:///{ROOT}/{e["file"]}" x="{e["x"]}" y="{e["y"]}" width="{e["w"]}" height="{e["h"]}" preserveAspectRatio="none"/>'
def write(s, fn):
    ff = ''.join(f'@font-face{{font-family:"{f[:-4]}";src:url("file:///{ROOT}/fonts/static/{f}")}}' for f in os.listdir(ROOT+'/fonts/static'))
    body = f'<svg xmlns="http://www.w3.org/2000/svg" width="{s["w"]}" height="{s["h"]}" viewBox="0 0 {s["w"]} {s["h"]}">'+''.join(el(k) for k in s['kids'])+'</svg>'
    h = fn[:-4]+'.html'
    open(h, 'w', encoding='utf8').write(f'<!doctype html><meta charset=utf8><style>{ff}*{{margin:0}}body{{overflow:hidden}}svg{{display:block}}</style>'+body)
    edge = next(p for p in (r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Google\Chrome\Application\chrome.exe', r'C:\Program Files\Microsoft\Edge\Application\msedge.exe') if os.path.exists(p))
    out = os.path.abspath(fn[:-4]+'_preview.png')
    import tempfile, shutil
    for attempt in range(3):
        prof = tempfile.mkdtemp(prefix='edgeprof_', dir=ROOT)
        if os.path.exists(out): os.remove(out)
        pr = subprocess.Popen([edge, '--headless=new', '--disable-gpu', '--no-first-run', '--hide-scrollbars', '--allow-file-access-from-files', f'--user-data-dir={prof}', f'--window-size={s["w"]},{s["h"]}', '--timeout=5000', f'--screenshot={out}', 'file:///'+os.path.abspath(h).replace('\\', '/')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try: pr.wait(40)
        except subprocess.TimeoutExpired:
            subprocess.run(['taskkill', '/T', '/F', '/PID', str(pr.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        shutil.rmtree(prof, ignore_errors=True)
        if os.path.exists(out): break
    print(os.path.basename(out), os.path.exists(out))