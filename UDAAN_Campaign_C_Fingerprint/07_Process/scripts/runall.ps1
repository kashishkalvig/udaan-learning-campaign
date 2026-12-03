param([switch]$deckOnly)
$S = 'C:\Users\Kalvig\AppData\Local\Temp\claude\7ef84d9702bc57cf\c0db155d-bd43-4ccb-856c-896245194c18\scratchpad\c'
$U = 'C:\Users\Kalvig\Documents\Mebin\UDAAN_Campaign_C_Fingerprint'
$ai = New-Object -ComObject Illustrator.Application; $ps = New-Object -ComObject Photoshop.Application
$fa = $ai.DoJavaScript("var r=[];for(var i=0;i<app.textFonts.length;i++){if(/Bricolage/.test(app.textFonts[i].name))r.push(app.textFonts[i].name)};r.length")
$fp = $ps.DoJavaScript("var r=[];for(var i=0;i<app.fonts.length;i++){if(/Bricolage/.test(app.fonts[i].postScriptName))r.push(app.fonts[i].postScriptName)};r.length")
"fonts AI=$fa PS=$fp"
if ([int]$fa -lt 6 -or [int]$fp -lt 6) { "FONTS-MISSING"; exit 2 }
if (-not $deckOnly) {
  & "$S\run.ps1" -app Illustrator -file "$S\build_ai.jsx" -jobs "[{scenes:['UDAANC_Master_KV'],ai:'01_Source_AI/UDAANC_Master_KV.ai'},{scenes:['UDAANC_Instagram_Post_1080x1080','UDAANC_Instagram_Story_1080x1920','UDAANC_Digital_Banner_1200x628'],ai:'01_Source_AI/UDAANC_Adaptations.ai'}]"
  & "$S\run.ps1" -app Photoshop -file "$S\build_ps.jsx" -jobs "['UDAANC_Digital_Banner_1200x628','UDAANC_Instagram_Post_1080x1080','UDAANC_Instagram_Story_1080x1920','UDAANC_Master_KV']"
  New-Item -ItemType Directory -Force "$S\build\final", "$S\build\ai" | Out-Null
  Copy-Item "$U\03_Exports\UDAANC_*.png" "$S\build\final\" -Force
  Get-ChildItem "$U\07_Process\scripts\_tmp_*.png" -ErrorAction SilentlyContinue | ForEach-Object { Move-Item $_.FullName (Join-Path "$S\build\ai" ($_.Name -replace '^_tmp_','')) -Force }
}
& "$S\run.ps1" -app Illustrator -file "$S\build_ai.jsx" -jobs "[{cols:2,nopng:true,scenes:['01_Cover','02_Visual_Identity_Moodboard','03_Master_KV','04_Adaptations','05_Rationale_1','06_Rationale_2'],ai:'01_Source_AI/UDAANC_Presentation.ai',pdf:'04_Presentation/UDAANC_Campaign_Presentation_One_of_a_Kind.pdf'}]"
$ai.DoJavaScript(@'
var log=[];app.userInteractionLevel=UserInteractionLevel.DONTDISPLAYALERTS;
var F=['UDAANC_Master_KV','UDAANC_Adaptations','UDAANC_Presentation'];
for(var k=0;k<F.length;k++){var d=app.open(new File('C:/Users/Kalvig/Documents/Mebin/UDAAN_Campaign_C_Fingerprint/01_Source_AI/'+F[k]+'.ai'));var fs={};for(var t=0;t<d.textFrames.length;t++)fs[d.textFrames[t].textRange.characterAttributes.textFont.name]=1;var n=[];for(var x in fs)n.push(x);log.push(F[k]+': artboards '+d.artboards.length+', live text '+d.textFrames.length+', paths '+d.pathItems.length+', swatches '+(d.spots.length-1)+', placed(links) '+d.placedItems.length+', rasters '+d.rasterItems.length+' fonts '+n.join(','));d.close(SaveOptions.DONOTSAVECHANGES)}
app.userInteractionLevel=UserInteractionLevel.DISPLAYALERTS;log.join('\n')
'@)
