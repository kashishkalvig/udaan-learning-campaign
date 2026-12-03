// Builds native Illustrator documents from scene JSON. JOBS injected by runner.
var ROOT = "C:/Users/Kalvig/AppData/Local/Temp/claude/7ef84d9702bc57cf/c0db155d-bd43-4ccb-856c-896245194c18/scratchpad/";
var OUT = "C:/Users/Kalvig/Documents/Mebin/UDAAN_Campaign_B_Multiple_Futures/";
app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
var NAMES = {'#2B2D72':'UDAAN Navy','#7B61FF':'UDAAN Purple','#FF6B6B':'UDAAN Coral','#FFC844':'UDAAN Yellow','#59C4B0':'UDAAN Teal','#F7F5EE':'UDAAN Cream','#FF8A3D':'UDAAN Plane Orange','#FFFDF8':'UDAAN Paper','#ECE7FF':'UDAAN Lilac','#FFE6E1':'UDAAN Answer-Sheet Pink','#FFD3CE':'UDAAN Pink Deep','#F23D6D':'UDAAN OMR Rose','#15123F':'UDAAN Ink','#2A2BE2':'UDAAN Ballpoint Blue','#FFB21E':'UDAAN Marigold','#FFCB5C':'UDAAN Marigold Light','#FF6B35':'UDAAN Kite Orange','#12A66A':'UDAAN Parrot Green','#3CC98D':'UDAAN Parrot Light','#14B8C4':'UDAAN Monsoon Teal','#B59CFF':'UDAAN Lilac','#FFFFFF':'UDAAN White','#FFD9AE':'UDAAN Wood','#CFF1F4':'UDAAN Sky'};
var doc, spots, fonts = {}, OX, OY = 0, log = [];
function read(p) { var f = new File(p); f.encoding = 'UTF-8'; f.open('r'); var s = f.read(); f.close(); return eval('(' + s + ')'); }
function col(hex) {
  hex = hex.toUpperCase();
  if (!spots[hex]) {
    var c = new RGBColor(); c.red = parseInt(hex.substr(1, 2), 16); c.green = parseInt(hex.substr(3, 2), 16); c.blue = parseInt(hex.substr(5, 2), 16);
    var s = doc.spots.add(); s.name = NAMES[hex] || ('UDAAN ' + hex); s.colorType = ColorModel.PROCESS; s.color = c;
    var sc = new SpotColor(); sc.spot = s; sc.tint = 100; spots[hex] = sc;
  }
  return spots[hex];
}
function font(n) { if (!fonts[n]) fonts[n] = app.textFonts.getByName(n); return fonts[n]; }
function P(x, y) { return [x + OX, -(y + OY)]; }
function onePath(parent, sub) {
  var it = parent.pathItems.add(), i, A = [];
  for (i = 0; i < sub.p.length; i++) A.push(P(sub.p[i][0], sub.p[i][1]));
  it.setEntirePath(A);
  for (i = 0; i < sub.p.length; i++) {
    var q = sub.p[i], pt = it.pathPoints[i];
    if (q[0] != q[2] || q[1] != q[3]) pt.leftDirection = P(q[2], q[3]);
    if (q[0] != q[4] || q[1] != q[5]) pt.rightDirection = P(q[4], q[5]);
  }
  it.closed = sub.c; return it;
}
function rgbc(hex) { var c = new RGBColor(); c.red = parseInt(hex.substr(1, 2), 16); c.green = parseInt(hex.substr(3, 2), 16); c.blue = parseInt(hex.substr(5, 2), 16); return c; }
function style(it, e) {
  if (e.grad) {
    var g = doc.gradients.add(); g.name = 'UDAAN ' + e.name + ' ' + doc.gradients.length; g.type = GradientType.LINEAR;
    while (g.gradientStops.length < e.grad.stops.length) g.gradientStops.add();
    for (var q = 0; q < e.grad.stops.length; q++) { var gs = g.gradientStops[q]; gs.rampPoint = Math.max(0, Math.min(100, e.grad.stops[q][0] * 100)); gs.midPoint = 50; gs.color = rgbc(e.grad.stops[q][1]); }
    var gc = new GradientColor(); gc.gradient = g; it.filled = true; it.fillColor = gc; it.stroked = false;
    it.rotate(-e.grad.angle, false, false, true, false, Transformation.CENTER); return;
  }
  if (e.fill) { it.filled = true; it.fillColor = col(e.fill); } else it.filled = false;
  if (e.stroke && e.sw) { it.stroked = true; it.strokeColor = col(e.stroke); it.strokeWidth = e.sw; it.strokeCap = e.cap == 'butt' ? StrokeCap.BUTTENDCAP : StrokeCap.ROUNDENDCAP; it.strokeJoin = StrokeJoin.ROUNDENDJOIN; } else it.stroked = false;
  if (e.op < 1) it.opacity = e.op * 100;
  if (e.blur) { try { it.applyEffect('<LiveEffect name="Adobe PSL Gaussian Blur"><Dict data="R blur ' + (e.blur / 2) + '"/></LiveEffect>'); } catch (x) { log.push('  blur skipped: ' + x); } }
}
function build(parent, e, asLayer) {
  var i;
  if (e.t == 'group') {
    var g;
    if (asLayer) { g = parent.layers.add(); } else g = parent.groupItems.add();
    g.name = e.name;
    for (i = 0; i < e.kids.length; i++) build(g, e.kids[i], asLayer > 1 ? asLayer - 1 : 0);
    return g;
  }
  if (e.t == 'path') {
    if (e.subs.length == 1) { var it = onePath(parent, e.subs[0]); style(it, e); it.name = e.name; return it; }
    var pg = parent.groupItems.add(); pg.name = e.name;
    for (i = 0; i < e.subs.length; i++) { var k = onePath(pg, e.subs[i]); style(k, e); }
    return pg;
  }
  if (e.t == 'text') {
    var t = parent.textFrames.pointText(P(e.x, e.y)); t.contents = e.s; t.name = e.name == 'letter' ? 'Letter ' + e.s : e.name;
    var ca = t.textRange.characterAttributes; ca.textFont = font(e.font); ca.size = e.size; ca.tracking = e.track; ca.autoLeading = false; ca.leading = e.lead; ca.fillColor = col(e.color); ca.stroked = false;
    t.textRange.paragraphAttributes.justification = e.just == 'c' ? Justification.CENTER : e.just == 'r' ? Justification.RIGHT : Justification.LEFT;
    t.textRange.paragraphAttributes.hyphenation = false;
    if (e.rot) { var gb0 = t.geometricBounds; t.rotate(-e.rot, true, true, true, true, Transformation.CENTER); }
    if (e.just != 'l') { var gb = t.geometricBounds, tg = P(e.x, e.y); t.translate(e.just == 'c' ? tg[0] - (gb[0] + gb[2]) / 2 : tg[0] - gb[2], 0); }
    return t;
  }
  if (e.t == 'image') {
    var ig = parent.groupItems.add(); ig.name = e.name;
    var pl = ig.placedItems.add(); pl.file = new File(ROOT + e.file); pl.width = e.w; pl.height = e.h; pl.position = P(e.x, e.y); pl.name = 'photo'; pl.embed();
    if (e.clip) { var c = onePath(ig, e.clip); c.filled = false; c.stroked = false; c.name = 'clip shape'; c.clipping = true; ig.clipped = true; }
    return ig;
  }
}
function png(d, idx, f, scale) {
  d.artboards.setActiveArtboardIndex(idx);
  var o = new ExportOptionsPNG24(); o.artBoardClipping = true; o.antiAliasing = true; o.transparency = false; o.horizontalScale = o.verticalScale = scale || 100;
  d.exportFile(new File(f), ExportType.PNG24, o);
}
for (var j = 0; j < JOBS.length; j++) {
  var J = JOBS[j];
  try {
    var S = [], x = 0, n; for (n = 0; n < J.scenes.length; n++) S.push(read(ROOT + 'b/build/' + J.scenes[n] + '.json'));
    doc = app.documents.add(DocumentColorSpace.RGB, S[0].w, S[0].h); spots = {};
    doc.rulerUnits = RulerUnits.Pixels;
    for (n = 0; n < S.length; n++) {
      var s = S[n]; if (J.cols) { x = (n % J.cols) * (s.w + 200); OY = Math.floor(n / J.cols) * (s.h + 200); } else OY = 0; OX = x;
      var r = [x, -OY, x + s.w, -OY - s.h];
      if (n == 0) doc.artboards[0].artboardRect = r; else doc.artboards.add(r);
      doc.artboards[n].name = s.name;
      var host = doc;
      if (S.length > 1) { host = doc.layers.add(); host.name = s.name; }
      for (var k = 0; k < s.kids.length; k++) {
        var e = s.kids[k];
        if (e.t != 'group') e = { t: 'group', name: e.name, kids: [e] };
        if (e.name == 'HERO' || S.length == 1) build(host, e, 1); else build(host, e, 1);
      }
      x += s.w + (J.gap || 200);
    }
    // remove default empty layer
    for (n = doc.layers.length - 1; n >= 0; n--) if (/^Layer 1$/.test(doc.layers[n].name) && doc.layers[n].pageItems.length == 0 && doc.layers[n].layers.length == 0) doc.layers[n].remove();
    for (n = 0; n < S.length; n++) if (!J.nopng) png(doc, n, OUT + '07_Process/scripts/_tmp_' + S[n].name + '.png', 100);
    doc.artboards.setActiveArtboardIndex(0); doc.selection = null;
    var o = new IllustratorSaveOptions(); o.pdfCompatible = true; o.compressed = true; o.embedICCProfile = true; o.fontSubsetThreshold = 0;
    doc.saveAs(new File(OUT + J.ai), o);
    if (J.pdf) { var po = new PDFSaveOptions(); po.preserveEditability = false; po.compatibility = PDFCompatibility.ACROBAT7; po.generateThumbnails = true; po.viewAfterSaving = false; doc.saveAs(new File(OUT + J.pdf), po); }
    log.push(J.ai + ' OK layers=' + doc.layers.length + ' paths=' + doc.pathItems.length + ' text=' + doc.textFrames.length + ' rasters=' + doc.rasterItems.length + ' placed=' + doc.placedItems.length);
    doc.close(SaveOptions.DONOTSAVECHANGES);
  } catch (err) { log.push(J.ai + ' ERR ' + err + ' @' + err.line); }
}
log.join('\n');
