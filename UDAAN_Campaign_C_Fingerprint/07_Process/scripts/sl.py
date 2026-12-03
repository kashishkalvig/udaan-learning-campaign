"""python sl.py <folder> <screenshot name> slide1 slide2 ... -> 2-up board"""
from PIL import Image
import sys, shutil
n = sys.argv[3:]; W = Image.new('RGB', (2000, (len(n)+1)//2*562), (60, 60, 66))
for i, k in enumerate(n):
    im = Image.open(f'{sys.argv[1]}/{k}.png').convert('RGB'); im = im.resize((996, round(996*im.height/im.width)), Image.LANCZOS).crop((0, 0, 996, 560)); W.paste(im, ((i % 2)*1004, (i//2)*562))
W.save('build/v.jpg', quality=90)
shutil.copy('build/v.jpg', 'c:/Users/Kalvig/Documents/Mebin/UDAAN_Campaign_C_Fingerprint/07_Process/screenshots/'+sys.argv[2])
