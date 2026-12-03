param(
    [string] $InstallDir = (Join-Path $env:LOCALAPPDATA 'Programs\Sensory')
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$example = Join-Path $InstallDir 'Cognia\examples\44-virtualized-percept-system'
$runner = Join-Path $InstallDir 'bin\cognia_system_run.exe'
$output = Join-Path $root ('snapshots\dpsh\reference-44-' + [guid]::NewGuid().ToString('N'))

& $runner --system (Join-Path $example 'virtualized-percept-system.cognia') `
    --artifact-manifest (Join-Path $example 'artifacts.json') `
    --input-stream (Join-Path $example 'input.jsonl') --until 10 --output-dir $output
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

$runtime = Get-Content -Raw -LiteralPath (Join-Path $output 'runtime.json') | ConvertFrom-Json
if ($runtime.status -ne 'scheduler-run-complete' -or
    -not $runtime.engines_started -or -not $runtime.engines_stopped -or
    $runtime.reports.records -lt 1 -or $runtime.output.records -lt 1) {
    throw 'Referenční systém nevytvořil očekávaný výstup.'
}
Write-Host "Artefakty referenčního běhu: $output"
