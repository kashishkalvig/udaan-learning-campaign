app.displayDialogs = DialogModes.NO;
var oR = app.preferences.rulerUnits; app.preferences.rulerUnits = Units.PIXELS;
var S = "C:/Users/Kalvig/AppData/Local/Temp/claude/7ef84d9702bc57cf/c0db155d-bd43-4ccb-856c-896245194c18/scratchpad/b/ph/";
var list = ['hero_c'], log = [];
for (var i = 0; i < list.length; i++) {
  try {
    var d = app.open(new File(S + list[i] + '.jpg'));
    if (d.mode != DocumentMode.RGB) d.changeMode(ChangeMode.RGB);
    d.activeLayer.isBackgroundLayer = false;
    var a = new ActionDescriptor(); a.putBoolean(stringIDToTypeID('sampleAllLayers'), false);
    executeAction(stringIDToTypeID('autoCutout'), a, DialogModes.NO);
    var m = new ActionDescriptor(); m.putClass(charIDToTypeID('Nw  '), charIDToTypeID('Chnl'));
    var r = new ActionReference(); r.putEnumerated(charIDToTypeID('Chnl'), charIDToTypeID('Chnl'), charIDToTypeID('Msk '));
    m.putReference(charIDToTypeID('At  '), r); m.putEnumerated(charIDToTypeID('Usng'), charIDToTypeID('UsrM'), charIDToTypeID('RvlS'));
    executeAction(charIDToTypeID('Mk  '), m, DialogModes.NO);
    var o = new PhotoshopSaveOptions(); o.layers = true;
    d.saveAs(new File(S + list[i] + '_cut.psd'), o, true);
    d.saveAs(new File(S + list[i] + '_cut.png'), new PNGSaveOptions(), true);
    log.push(list[i] + ' ok'); d.close(SaveOptions.DONOTSAVECHANGES);
  } catch (e) { log.push(list[i] + ' ERR ' + e); }
}
app.preferences.rulerUnits = oR; log.join('\n');
