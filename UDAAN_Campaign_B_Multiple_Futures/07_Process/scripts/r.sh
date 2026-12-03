S="C:/Users/Kalvig/AppData/Local/Temp/claude/7ef84d9702bc57cf/c0db155d-bd43-4ccb-856c-896245194c18/scratchpad"; cd "$S"
PYTHONPATH=b venv/Scripts/python b/${MOD:-scenes_b}.py $1 && venv/Scripts/python -c "
from PIL import Image
im=Image.open('b/build/$1_preview.png').convert('RGB');im.thumbnail((1920,1920));im.save('b/build/v.jpg',quality=88)" && cp b/build/v.jpg "c:/Users/Kalvig/Documents/Mebin/UDAAN_Campaign_B_Multiple_Futures/07_Process/screenshots/$2.jpg"
