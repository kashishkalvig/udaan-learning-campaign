param([string]$app, [string]$file, [string]$jobs)
$a = New-Object -ComObject "$app.Application"
$s = [IO.File]::ReadAllText($file, [Text.Encoding]::UTF8)
$a.DoJavaScript("var JOBS=$jobs;`n" + $s)
