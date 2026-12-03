$ErrorActionPreference = 'Stop'
$response = Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:8765/api/snapshot' -ContentType 'application/json' -Body '{}'
Write-Host ("Snapshot: " + $response.path)

