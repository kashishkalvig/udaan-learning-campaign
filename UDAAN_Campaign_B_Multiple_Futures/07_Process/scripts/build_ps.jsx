// Builds native layered Photoshop documents from scene JSON. JOBS injected by runner.
var ROOT = "C:/Users/Kalvig/AppData/Local/Temp/claude/7ef84d9702bc57cf/c0db155d-bd43-4ccb-856c-896245194c18/scratchpad/";
var OUT = "C:/Users/Kalvig/Documents/Mebin/UDAAN_Campaign_B_Multiple_Futures/";
app.displayDialogs = DialogModes.NO;
var oR = app.preferences.rulerUnits, oT = app.preferences.typeUnits;
app.preferences.rulerUnits = Units.PIXELS; app.preferences.typeUnits = TypeUnits.PIXELS;
var c = charIDToTypeID, s = stringIDToTypeID, doc, log = [], CUR = '';
function read(p) { var f = new File(p); f.encoding = 'UTF-8'; f.open('r'); var t = f.read(); f.close(); return eval('(' + t + ')'); }
function rgb(h) { return [parseInt(h.substr(1, 2), 16), parseInt(h.substr(3, 2), 16), parseInt(h.substr(5, 2), 16)]; }
function rgbD(h) { var v = rgb(h), d = new ActionDescriptor(); d.putDouble(c('Rd  '), v[0]); d.putDouble(c('Grn '), v[1]); d.putDouble(c('Bl  '), v[2]); return d; }
function solid(h) { var d = new ActionDescriptor(); d.putObject(c('Clr '), c('RGBC'), rgbD(h)); return d; }
function subs(list) {
  var A = [];
  for (var i = 0; i < list.length; i++) {
    var sp = new SubPathInfo(), E = [];
    for (var j = 0; j < list[i].p.length; j++) {
      var q = list[i].p[j], pp = new PathPointInfo();
      pp.kind = (q[0] == q[2] && q[1] == q[3]) || (q[0] == q[4] && q[1] == q[5]) ? PointKind.CORNERPOINT : PointKind.SMOOTHPOINT;
      pp.anchor = [q[0], q[1]]; pp.leftDirection = [q[4], q[5]]; pp.rightDirection = [q[2], q[3]]; E.push(pp);
    }
    sp.closed = list[i].c; sp.operation = ShapeOperation.SHAPEADD; sp.entireSubPath = E; A.push(sp);
  }
  return A;
}
function dummy(parent) { var l = parent.artLayers.add(); doc.activeLayer = l; return l; }
function delId(id) { var d = new ActionDescriptor(), r = new ActionReference(); r.putIdentifier(c('Lyr '), id); d.putReference(c('null'), r); executeAction(c('Dlt '), d, DialogModes.NO); }
function shape(parent, e) {
  if (!e.fill && e.subs.length > 1) {
    var multi = true, i;
    if (multi) { var g = parent.layerSets.add(); g.name = e.name; for (i = 0; i < e.subs.length; i++) shape(g, { name: 'stroke ' + (i + 1), subs: [e.subs[i]], fill: e.fill, stroke: e.stroke, sw: e.sw, cap: e.cap, op: e.op }); return g; }
  }
  var dm = dummy(parent);
  var p = doc.pathItems.add('tmp' + (new Date()).getTime(), subs(e.subs)); p.select();
  var d = new ActionDescriptor(), r = new ActionReference(); r.putClass(s('contentLayer')); d.putReference(c('null'), r);
  var u = new ActionDescriptor();
  if (e.grad) {
    var gd = new ActionDescriptor(), gg = new ActionDescriptor(); gg.putString(c('Nm  '), 'UDAAN ' + e.name); gg.putEnumerated(c('GrdF'), c('GrdF'), c('CstS')); gg.putDouble(c('Intr'), 4096);
    var cl = new ActionList(), tl = new ActionList();
    for (var q = 0; q < e.grad.stops.length; q++) { cl.putObject(c('Clrt'), stop(e.grad.stops[q][1], Math.round(e.grad.stops[q][0] * 4096))); tl.putObject(c('TrnS'), tstop(Math.round(e.grad.stops[q][0] * 4096))); }
    gg.putList(c('Clrs'), cl); gg.putList(c('Trns'), tl);
    gd.putUnitDouble(c('Angl'), c('#Ang'), -e.grad.angle); gd.putEnumerated(c('Type'), c('GrdT'), c('Lnr ')); gd.putObject(c('Grad'), c('Grdn'), gg);
    u.putObject(c('Type'), s('gradientLayer'), gd);
  } else u.putObject(c('Type'), s('solidColorLayer'), solid(e.fill || '#000000'));
  if (e.stroke && e.sw) {
    var st = new ActionDescriptor();
    st.putInteger(s('strokeStyleVersion'), 2); st.putBoolean(s('strokeEnabled'), true); st.putBoolean(s('fillEnabled'), !!e.fill);
    st.putUnitDouble(s('strokeStyleLineWidth'), c('#Pxl'), e.sw); st.putUnitDouble(s('strokeStyleLineDashOffset'), c('#Pnt'), 0); st.putDouble(s('strokeStyleMiterLimit'), 100);
    st.putEnumerated(s('strokeStyleLineCapType'), s('strokeStyleLineCapType'), s(e.cap == 'butt' ? 'strokeStyleButtCap' : 'strokeStyleRoundCap'));
    st.putEnumerated(s('strokeStyleLineJoinType'), s('strokeStyleLineJoinType'), s('strokeStyleRoundJoin'));
    st.putEnumerated(s('strokeStyleLineAlignment'), s('strokeStyleLineAlignment'), s('strokeStyleAlignCenter'));
    st.putBoolean(s('strokeStyleScaleLock'), false); st.putBoolean(s('strokeStyleStrokeAdjust'), false); st.putList(s('strokeStyleLineDashSet'), new ActionList());
    st.putEnumerated(s('strokeStyleBlendMode'), c('BlnM'), c('Nrml')); st.putUnitDouble(s('strokeStyleOpacity'), c('#Prc'), 100);
    st.putObject(s('strokeStyleContent'), s('solidColorLayer'), solid(e.stroke)); st.putDouble(s('strokeStyleResolution'), 72);
    u.putObject(s('strokeStyle'), s('strokeStyle'), st);
  }
  d.putObject(c('Usng'), s('contentLayer'), u);
  executeAction(c('Mk  '), d, DialogModes.NO);
  var l = doc.activeLayer; l.name = e.name; if (e.op < 1) l.opacity = e.op * 100;
  p.remove();
  if (e.blur) { try { var fd = new ActionDescriptor(), fr = new ActionReference(); fr.putEnumerated(c('Lyr '), c('Ordn'), c('Trgt')); fd.putReference(c('null'), fr); var fl = new ActionDescriptor(); fl.putUnitDouble(s('vectorMaskFeather'), c('#Pxl'), e.blur); fd.putObject(c('T   '), c('Lyr '), fl); executeAction(c('setd'), fd, DialogModes.NO); } catch (x) { log.push('  feather skipped ' + x); } }
  return l;
}
function text(parent, e) {
  var l = parent.artLayers.add(); l.kind = LayerKind.TEXT; var t = l.textItem;
  t.kind = TextType.POINTTEXT; t.contents = e.s; t.font = e.font; t.size = new UnitValue(e.size, 'px');
  t.useAutoLeading = false; t.leading = new UnitValue(e.lead, 'px'); t.tracking = e.track;
  var v = rgb(e.color), k = new SolidColor(); k.rgb.red = v[0]; k.rgb.green = v[1]; k.rgb.blue = v[2]; t.color = k;
  t.justification = e.just == 'c' ? Justification.CENTER : e.just == 'r' ? Justification.RIGHT : Justification.LEFT;
  t.antiAliasMethod = AntiAlias.STRONG; t.position = [new UnitValue(e.x, 'px'), new UnitValue(e.y, 'px')];
  if (e.rot) l.rotate(e.rot, AnchorPosition.MIDDLECENTER);
  if (e.just == 'c') { var b = l.bounds; l.translate(new UnitValue(e.x - (b[0].as('px') + b[2].as('px')) / 2, 'px'), new UnitValue(0, 'px')); }
  l.name = e.name == 'letter' ? 'Letter ' + e.s : e.name; return l;
}
function adj(type, desc, name) {
  var d = new ActionDescriptor(), r = new ActionReference(); r.putClass(c('AdjL')); d.putReference(c('null'), r);
  var u = new ActionDescriptor(); u.putObject(c('Type'), type, desc); d.putObject(c('Usng'), c('AdjL'), u);
  executeAction(c('Mk  '), d, DialogModes.NO); doc.activeLayer.name = name; doc.activeLayer.grouped = true; return doc.activeLayer;
}
function stop(h, loc) { var x = new ActionDescriptor(); x.putObject(c('Clr '), c('RGBC'), rgbD(h)); x.putEnumerated(c('Type'), c('Clry'), c('UsrS')); x.putInteger(c('Lctn'), loc); x.putInteger(c('Mdpn'), 50); return x; }
function tstop(loc) { var x = new ActionDescriptor(); x.putUnitDouble(c('Opct'), c('#Prc'), 100); x.putInteger(c('Lctn'), loc); x.putInteger(c('Mdpn'), 50); return x; }
function image(parent, e) {
  var g = parent.layerSets.add(); g.name = e.name;
  var dm = dummy(g);
  var d = new ActionDescriptor(); d.putPath(c('null'), new File(ROOT + e.file)); d.putEnumerated(c('FTcs'), c('QCSt'), c('Qcsa'));
  executeAction(c('Plc '), d, DialogModes.NO);
  var l = doc.activeLayer; l.name = 'Photo (smart object)';
  var b = l.bounds; l.resize(e.w / (b[2].as('px') - b[0].as('px')) * 100, e.h / (b[3].as('px') - b[1].as('px')) * 100, AnchorPosition.TOPLEFT);
  b = l.bounds; l.translate(new UnitValue(e.x - b[0].as('px'), 'px'), new UnitValue(e.y - b[1].as('px'), 'px'));
  b = l.bounds; log.push('  photo bounds ' + b.join(',') + ' target ' + [e.x, e.y, e.x + e.w, e.y + e.h].join(','));
  if (e.clip) {
    doc.activeLayer = l; var p = doc.pathItems.add('clip', subs([e.clip])); p.select();
    var v = new ActionDescriptor(), r1 = new ActionReference(); r1.putClass(c('Path')); v.putReference(c('null'), r1);
    var r2 = new ActionReference(); r2.putEnumerated(c('Path'), c('Path'), s('vectorMask')); v.putReference(c('At  '), r2);
    var r3 = new ActionReference(); r3.putEnumerated(c('Path'), c('Ordn'), c('Trgt')); v.putReference(c('Usng'), r3);
    executeAction(c('Mk  '), v, DialogModes.NO); p.remove();
  }
  for (var q = g.artLayers.length - 1; q >= 0; q--) if (g.artLayers[q].name != l.name) g.artLayers[q].remove(); doc.activeLayer = l;
  if (e.fx != 'duo') return;
  var ch = new ActionDescriptor(); ch.putBoolean(c('Mnch'), true); var gr = new ActionDescriptor(); gr.putUnitDouble(c('Rd  '), c('#Prc'), 45); gr.putUnitDouble(c('Grn '), c('#Prc'), 40); gr.putUnitDouble(c('Bl  '), c('#Prc'), 15); ch.putObject(c('Gry '), c('ChMx'), gr);
  adj(c('ChnM'), ch, '1 Black & white');
  var lv = new ActionDescriptor(), al = new ActionList(), la = new ActionDescriptor(), lr = new ActionReference(); lr.putEnumerated(c('Chnl'), c('Chnl'), c('Cmps')); la.putReference(c('Chnl'), lr);
  var inp = new ActionList(); inp.putInteger(10); inp.putInteger(224); la.putList(c('Inpt'), inp); la.putDouble(c('Gmm '), 1.0); al.putObject(c('LvlA'), la); lv.putList(c('Adjs'), al);
  adj(c('Lvls'), lv, '2 Contrast');
  var gm = new ActionDescriptor(), gd = new ActionDescriptor(); gd.putString(c('Nm  '), 'UDAAN Ink to White'); gd.putEnumerated(c('GrdF'), c('GrdF'), c('CstS')); gd.putDouble(c('Intr'), 4096);
  var cl = new ActionList(); cl.putObject(c('Clrt'), stop('#12103A', 0)); cl.putObject(c('Clrt'), stop('#FFFFFF', 4096)); gd.putList(c('Clrs'), cl);
  var tl = new ActionList(); tl.putObject(c('TrnS'), tstop(0)); tl.putObject(c('TrnS'), tstop(4096)); gd.putList(c('Trns'), tl);
  gm.putObject(c('Grad'), c('Grdn'), gd);
  adj(c('GdMp'), gm, '3 Ink duotone (gradient map)');
}
function makeNode(parent, e) {
  CUR = e.name;
  if (e.t == 'group') { var g = parent.layerSets.add(); g.name = e.name; for (var i = 0; i < e.kids.length; i++) makeNode(g, e.kids[i]); }
  else if (e.t == 'path') shape(parent, e);
  else if (e.t == 'text') text(parent, e);
  else image(parent, e);
}
for (var j = 0; j < JOBS.length; j++) {
  try {
    var S = read(ROOT + 'b/build/' + JOBS[j] + '.json');
    doc = app.documents.add(new UnitValue(S.w, 'px'), new UnitValue(S.h, 'px'), 72, S.name, NewDocumentMode.RGB, DocumentFill.WHITE, 1, BitsPerChannelType.EIGHT, 'sRGB IEC61966-2.1');
    var base = doc.activeLayer;
    for (var k = 0; k < S.kids.length; k++) makeNode(doc, S.kids[k]);
    base.remove();
    var o = new PhotoshopSaveOptions(); o.layers = true; o.embedColorProfile = true; o.alphaChannels = true;
    doc.saveAs(new File(OUT + '02_Source_PSD/' + S.name + '.psd'), o, false);
    var po = new PNGSaveOptions(); po.compression = 6; doc.saveAs(new File(OUT + '03_Exports/' + S.name + '.png'), po, true);
    log.push(S.name + ' OK top-level groups=' + doc.layerSets.length + ' size=' + doc.width + 'x' + doc.height);
    doc.close(SaveOptions.DONOTSAVECHANGES);
  } catch (err) { log.push(JOBS[j] + ' ERR ' + err + ' @' + err.line + ' in ' + CUR); }
}
app.preferences.rulerUnits = oR; app.preferences.typeUnits = oT;
log.join('\n');
