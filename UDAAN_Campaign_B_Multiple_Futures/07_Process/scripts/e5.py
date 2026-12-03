a=open('adapt_b.py',encoding='utf8').read()
a=a.replace("""    c, cw = cta(0, 0, 100, 'Discover Your Path', 40, fill='white', fg='navy')
    c = tx(c, lambda x, y: (x+(W-cw)/2, y+1470), 1)""","""    _, cw = cta(0, 0, 100, 'Discover Your Path', 40, fill='white', fg='navy')
    c = cta((W-cw)/2, 1470, 100, 'Discover Your Path', 40, fill='white', fg='navy')[0]""")
a=a.replace("group('HERO', [girl, burst('burst lines', 560, 300, 40, 80, [120, 142, 164], 5, 'navy')])","group('HERO', [girl])")
open('adapt_b.py','w',encoding='utf8',newline='\n').write(a)

j=open('build_ai.jsx',encoding='utf8').read()
j=j.replace('var OUT = "C:/Users/Kalvig/Documents/Mebin/UDAAN_Campaign/";','var OUT = "C:/Users/Kalvig/Documents/Mebin/UDAAN_Campaign_B_Multiple_Futures/";')
j=j.replace("var NAMES = {","var NAMES = {'#2B2D72':'UDAAN Navy','#7B61FF':'UDAAN Purple','#FF6B6B':'UDAAN Coral','#FFC844':'UDAAN Yellow','#59C4B0':'UDAAN Teal','#F7F5EE':'UDAAN Cream','#FF8A3D':'UDAAN Plane Orange','#FFFDF8':'UDAAN Paper','#ECE7FF':'UDAAN Lilac',")
j=j.replace("""function style(it, e) {
  if (e.fill) {""","""function rgbc(hex) { var c = new RGBColor(); c.red = parseInt(hex.substr(1, 2), 16); c.green = parseInt(hex.substr(3, 2), 16); c.blue = parseInt(hex.substr(5, 2), 16); return c; }
function style(it, e) {
  if (e.grad) {
    var g = doc.gradients.add(); g.name = 'UDAAN ' + e.name + ' ' + doc.gradients.length; g.type = GradientType.LINEAR;
    while (g.gradientStops.length < e.grad.stops.length) g.gradientStops.add();
    for (var q = 0; q < e.grad.stops.length; q++) { var gs = g.gradientStops[q]; gs.rampPoint = Math.max(0, Math.min(100, e.grad.stops[q][0] * 100)); gs.midPoint = 50; gs.color = rgbc(e.grad.stops[q][1]); }
    var gc = new GradientColor(); gc.gradient = g; it.filled = true; it.fillColor = gc; it.stroked = false;
    it.rotate(-e.grad.angle, false, false, true, false, Transformation.CENTER); return;
  }
  if (e.fill) {""")
j=j.replace("""  if (e.op < 1) it.opacity = e.op * 100;
}""","""  if (e.op < 1) it.opacity = e.op * 100;
  if (e.blur) { try { it.applyEffect('<LiveEffect name="Adobe PSL Gaussian Blur"><Dict data="R blur ' + (e.blur / 2) + '"/></LiveEffect>'); } catch (x) { log.push('  blur skipped: ' + x); } }
}""")
j=j.replace("""    if (e.just != 'l') {""","""    if (e.rot) { var gb0 = t.geometricBounds; t.rotate(-e.rot, true, true, true, true, Transformation.CENTER); }
    if (e.just != 'l') {""")
open('build_ai.jsx','w',encoding='utf8',newline='\n').write(j)

p=open('build_ps.jsx',encoding='utf8').read()
p=p.replace('var OUT = "C:/Users/Kalvig/Documents/Mebin/UDAAN_Campaign/";','var OUT = "C:/Users/Kalvig/Documents/Mebin/UDAAN_Campaign_B_Multiple_Futures/";')
p=p.replace("  var u = new ActionDescriptor(); u.putObject(c('Type'), s('solidColorLayer'), solid(e.fill || '#000000'));","""  var u = new ActionDescriptor();
  if (e.grad) {
    var gd = new ActionDescriptor(), gg = new ActionDescriptor(); gg.putString(c('Nm  '), 'UDAAN ' + e.name); gg.putEnumerated(c('GrdF'), c('GrdF'), c('CstS')); gg.putDouble(c('Intr'), 4096);
    var cl = new ActionList(), tl = new ActionList();
    for (var q = 0; q < e.grad.stops.length; q++) { cl.putObject(c('Clrt'), stop(e.grad.stops[q][1], Math.round(e.grad.stops[q][0] * 4096))); tl.putObject(c('TrnS'), tstop(Math.round(e.grad.stops[q][0] * 4096))); }
    gg.putList(c('Clrs'), cl); gg.putList(c('Trns'), tl);
    gd.putUnitDouble(c('Angl'), c('#Ang'), -e.grad.angle); gd.putEnumerated(c('Type'), c('GrdT'), c('Lnr ')); gd.putObject(c('Grad'), c('Grdn'), gg);
    u.putObject(c('Type'), s('gradientLayer'), gd);
  } else u.putObject(c('Type'), s('solidColorLayer'), solid(e.fill || '#000000'));""")
p=p.replace("""  var l = doc.activeLayer; l.name = e.name; if (e.op < 1) l.opacity = e.op * 100;
  p.remove(); return l;""","""  var l = doc.activeLayer; l.name = e.name; if (e.op < 1) l.opacity = e.op * 100;
  p.remove();
  if (e.blur) { try { var fd = new ActionDescriptor(), fr = new ActionReference(); fr.putEnumerated(c('Lyr '), c('Ordn'), c('Trgt')); fd.putReference(c('null'), fr); var fl = new ActionDescriptor(); fl.putUnitDouble(s('vectorMaskFeather'), c('#Pxl'), e.blur); fd.putObject(c('T   '), c('Lyr '), fl); executeAction(c('setd'), fd, DialogModes.NO); } catch (x) { log.push('  feather skipped ' + x); } }
  return l;""")
p=p.replace("""  if (e.just == 'c') {""","""  if (e.rot) l.rotate(e.rot, AnchorPosition.MIDDLECENTER);
  if (e.just == 'c') {""")
p=p.replace("d.putPath(c('null'), new File(ROOT + 'ph/' + e.src + '_cut.psd'));","d.putPath(c('null'), new File(ROOT + e.file));")
p=p.replace("l.name = 'Photo (smart object: colour original + cut-out mask)';","l.name = 'Photo (smart object)';")
p=p.replace("  var ch = new ActionDescriptor(); ch.putBoolean(c('Mnch'), true);","  if (e.fx != 'duo') return;\n  var ch = new ActionDescriptor(); ch.putBoolean(c('Mnch'), true);")
open('build_ps.jsx','w',encoding='utf8',newline='\n').write(p)
for n,s in (('ai',j),('ps',p)): print(n, s.count('UDAAN_Campaign_B'), 'grad' in s, 'rot' in s)
