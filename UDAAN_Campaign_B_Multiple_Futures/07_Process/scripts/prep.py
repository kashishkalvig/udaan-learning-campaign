"""Crop cut-outs to their alpha bbox; feather straight photo-edge cuts so they melt into the background."""
from PIL import Image
import numpy as np
def prep(src, dst, fade_left=0, fade_bottom=0, fade_right=0):
    im = Image.open(src).convert('RGBA'); im = im.crop(im.getbbox()); a = np.asarray(im).astype(float); h, w = a.shape[:2]
    m = np.ones((h, w))
    if fade_left: m *= np.clip(np.arange(w)/fade_left, 0, 1)[None, :]**1.4
    if fade_right: m *= np.clip((w-1-np.arange(w))/fade_right, 0, 1)[None, :]**1.4
    if fade_bottom: m *= np.clip((h-1-np.arange(h))/fade_bottom, 0, 1)[:, None]
    a[..., 3] *= m; Image.fromarray(a.round().astype('uint8'), 'RGBA').save(dst); print(dst, (w, h))
prep('ph/hero_a_cut.png', 'ph/hero_a_fx.png', fade_left=260)
prep('ph/boy_a_cut.png', 'ph/boy_a_fx.png', fade_bottom=60)
prep('ph/hero_c_cut.png', 'ph/hero_c_fx.png', fade_bottom=30)
