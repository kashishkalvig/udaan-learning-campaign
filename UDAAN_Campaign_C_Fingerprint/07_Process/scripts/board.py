"""python board.py <folder> <suffix> <out.jpg> [screenshot name]"""
import sys, shutil
from PIL import Image
folder, suf, out = sys.argv[1:4]
n = ['UDAANC_Master_KV', 'UDAANC_Instagram_Post_1080x1080', 'UDAANC_Instagram_Story_1080x1920', 'UDAANC_Digital_Banner_1200x628']
I = [Image.open(f'{folder}/{k}{suf}.png').convert('RGB') for k in n]
fw = lambda i, w: i.resize((w, round(i.height*w/i.width)), Image.LANCZOS)
W = Image.new('RGB', (2000, 1640), (60, 60, 66))
W.paste(fw(I[0], 1400), (0, 0)); W.paste(fw(I[2], 590), (1410, 0)); W.paste(fw(I[1], 830), (0, 800)); W.paste(fw(I[3], 1080), (880, 1066))
W.save(out, quality=88)
if len(sys.argv) > 4:
    shutil.copy(out, 'c:/Users/Kalvig/Documents/Mebin/UDAAN_Campaign_C_Fingerprint/07_Process/screenshots/'+sys.argv[4])
