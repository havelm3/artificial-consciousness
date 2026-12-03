$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$python = Get-Command python -ErrorAction SilentlyContinue
if ($null -eq $python) { throw 'Python nebyl nalezen v PATH.' }
& $python.Source (Join-Path $root 'training\generate_curriculum.py')
& $python.Source (Join-Path $root 'app\server.py')

