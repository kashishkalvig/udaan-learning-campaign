# Duotone (ink -> white) cutouts used as embedded images in the AI file and previews
from PIL import Image
import numpy as np, os
os.makedirs('build', exist_ok=True)
def duo(src, dst, g=1.0, lo=.04, hi=.93, wt=(.45, .40, .15), ink=(0x12, 0x10, 0x3a)):
    im = Image.open(src).convert('RGBA'); a = np.asarray(im).astype(float)/255
    l = (a[..., :3]*np.array(wt)).sum(-1); l = np.clip((l-lo)/(hi-lo), 0, 1)**g
    l = np.clip(l-0.06*np.sin(l*2*np.pi), 0, 1)[..., None]
    c = np.array(ink)/255*(1-l)+np.array([1, 1, 1])*l
    o = Image.fromarray((np.dstack([c, a[..., 3:]])*255).round().astype('uint8'), 'RGBA')
    bb = o.getbbox(); o = o.crop(bb); o.save(dst); print(dst, o.size, bb)
duo('ph/boyFloral_cut.png', 'build/hero_duo.png', g=1.0, hi=.88)
duo('ph/boyGlasses_cut.png', 'build/boyGlasses_duo.png', g=.6, hi=.75)
duo('ph/girlRed_cut.png', 'build/girlRed_duo.png', g=.9, hi=.85, lo=.12)
duo('ph/jumpA_cut.png', 'build/jumpA_duo.png', g=.75, hi=.8)
