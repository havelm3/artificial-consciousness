$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$cognia = 'C:\Users\havel\AppData\Local\Programs\Sensory\bin\cognia.exe'
if (-not (Test-Path -LiteralPath $cognia)) { throw "Cognia nebyla nalezena: $cognia" }
& $cognia (Join-Path $root 'cognia\amy_brain.cognia')
if ($LASTEXITCODE -ne 0) { throw "Validace Cognia selhala s kódem $LASTEXITCODE" }
$python = Get-Command python -ErrorAction Stop
& $python.Source -m py_compile (Join-Path $root 'app\server.py') (Join-Path $root 'training\generate_curriculum.py')
if ($LASTEXITCODE -ne 0) { throw 'Validace Pythonu selhala.' }
Write-Host 'Validace dokončena.'

