$machinePath = [Environment]::GetEnvironmentVariable('Path','Machine')
$userPath = [Environment]::GetEnvironmentVariable('Path','User')

Write-Host "=== Claude found in Machine PATH? ==="
$machinePath -split ';' | Where-Object { $_ -match 'claude|Claude' } | ForEach-Object { Write-Host $_ }

Write-Host ""
Write-Host "=== Claude found in User PATH? ==="
$userPath -split ';' | Where-Object { $_ -match 'claude|Claude' } | ForEach-Object { Write-Host $_ }

Write-Host ""
Write-Host "=== Searching for claude binary... ==="
$searchPaths = @(
    "$env:ProgramFiles\Claude",
    "$env:LocalAppData\Programs\Claude",
    "$env:APPDATA\npm",
    "$env:USERPROFILE\AppData\Local\Programs\Claude",
    "$env:USERPROFILE\AppData\Roaming\npm"
)
foreach ($p in $searchPaths) {
    if (Test-Path $p) {
        Write-Host "Directory exists: $p"
        Get-ChildItem $p -Filter "claude.*" 2>$null | ForEach-Object { Write-Host "  -> $($_.FullName)" }
    }
}

Write-Host ""
Write-Host "=== Trying where.exe ==="
cmd /c "where claude 2>&1"

Write-Host ""
Write-Host "=== Claude version (with full PATH) ==="
$env:Path = "$machinePath;$userPath"
claude --version 2>&1