"""Downscaled copies of photos/finals for the deck AI, and point deck JSON at them."""
from PIL import Image
import os, glob
os.makedirs('ph_s', exist_ok=True); os.makedirs('final_s', exist_ok=True)
for f in glob.glob('ph/*.jpg') + glob.glob('ph/*.png'):
    n = os.path.basename(f)
    if n.startswith('t_'): continue
    im = Image.open(f); im.thumbnail((1400, 1400))
    if n.endswith('.jpg'): im.save('ph_s/' + n, quality=88)
    else: im.save('ph_s/' + n)
for f in glob.glob('final/*.png'):
    im = Image.open(f).convert('RGB'); im.thumbnail((1920, 1920)); im.save('final_s/' + os.path.basename(f))
for n in ['B_01_Cover', 'B_02_Moodboard', 'B_03_Master_KV', 'B_04_Adaptations', 'B_05_Rationale', 'B_06_Campaign_Board']:
    s = open(f'build/{n}.json').read().replace('"b/ph/', '"b/ph_s/').replace('"b/final/', '"b/final_s/')
    open(f'build/{n}.json', 'w').write(s); print(n, s.count('ph_s/'), s.count('final_s/'))
