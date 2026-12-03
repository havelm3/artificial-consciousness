param(
    [Parameter(Mandatory)] [string] $Artifact,
    [Parameter(Mandatory)] [ValidateNotNullOrEmpty()] [string] $Prompt,
    [ValidateRange(1, 128)] [int] $MaxNewTokens = 16,
    [string] $BinDir = (Join-Path $env:LOCALAPPDATA 'Programs\Sensory\bin')
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$runner = (Resolve-Path -LiteralPath (Join-Path $BinDir 'cognia_transformer_run.exe')).Path
$checkpoint = (Resolve-Path -LiteralPath $Artifact).Path
$model = Join-Path $root 'cognia\amy_language.cognia'
& $runner $Prompt $MaxNewTokens --model $model --network AmyLanguage --artifact $checkpoint
exit $LASTEXITCODE
