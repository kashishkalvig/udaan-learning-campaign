import sys, shutil
from PIL import Image
folder, out = sys.argv[1:3]
n = ['UDAAN_B_Master_KV', 'UDAAN_B_Instagram_Post_1080x1080', 'UDAAN_B_Instagram_Story_1080x1920', 'UDAAN_B_Digital_Banner_1200x628']
I = [Image.open(f'{folder}/{k}.png').convert('RGB') for k in n]
fw = lambda i, w: i.resize((w, round(i.height*w/i.width)), Image.LANCZOS)
W = Image.new('RGB', (2000, 1640), (60, 60, 66))
W.paste(fw(I[0], 1400), (0, 0)); W.paste(fw(I[2], 590), (1410, 0)); W.paste(fw(I[1], 830), (0, 800)); W.paste(fw(I[3], 1080), (880, 1066))
W.save('build/v.jpg', quality=88)
if len(sys.argv) > 3: shutil.copy('build/v.jpg', 'c:/Users/Kalvig/Documents/Mebin/UDAAN_Campaign_B_Multiple_Futures/07_Process/screenshots/'+sys.argv[3])
