# Keeps launching short batches until each rule has at least TargetRows data rows.

param(
    [int]$TargetRows = 40,
    [int]$BatchesPerLaunch = 2,
    [string]$Budget = "budget_0.1_n4"
)

$ErrorActionPreference = "Continue"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$ExeDir = Join-Path $RepoRoot "Kod\LstarDTFA"
$RawDir = Join-Path $RepoRoot "AccuracyResults\$Budget\raw"
$Exe = Join-Path $ExeDir "LstarDTFA_accuracy_n3.exe"
if (-not (Test-Path $Exe)) {
    $Exe = Join-Path $ExeDir "LstarDTFA_accuracy.exe"
}

if (-not (Test-Path $Exe)) {
    throw "Missing executable. Build with g++ -std=c++20 -O2 -o LstarDTFA_accuracy.exe LstarDTFA.cpp"
}

New-Item -ItemType Directory -Force -Path $RawDir | Out-Null

function Count-Rows([string]$Prefix) {
    $total = 0
    Get-ChildItem -Path $RawDir -Filter ($Prefix + "*.csv") -ErrorAction SilentlyContinue | ForEach-Object {
        $lines = @(Get-Content $_.FullName -ErrorAction SilentlyContinue)
        if ($lines.Count -gt 1) { $total += ($lines.Count - 1) }
    }
    return $total
}

$suites = @(
    @{ Name = "connectivity"; Prefix = "ConnectivityTestResults_"; Arg = "connectivity" },
    @{ Name = "distributivity"; Prefix = "DistributivityTestResults_"; Arg = "distributivity" },
    @{ Name = "elimination"; Prefix = "EliminationTestResults_"; Arg = "elimination" }
)

foreach ($s in $suites) {
    while ($true) {
        $n = Count-Rows $s.Prefix
        Write-Host ("[{0}] rows so far: {1} / {2}" -f $s.Name, $n, $TargetRows)
        if ($n -ge $TargetRows) { break }

        Write-Host ("Launching {0} x{1} batches..." -f $s.Arg, $BatchesPerLaunch)
        Push-Location $ExeDir
        try {
            & $Exe $s.Arg $BatchesPerLaunch
            $code = $LASTEXITCODE
        } finally {
            Pop-Location
        }
        Write-Host ("Exit code: {0}" -f $code)
        Start-Sleep -Seconds 1
    }
}

Write-Host "Target reached for all suites. Merging and analyzing..."
Push-Location $RepoRoot
python (Join-Path $RepoRoot "AccuracyResults\merge_accuracy_csv.py") --budget $Budget
python (Join-Path $RepoRoot "AccuracyResults\analyze_accuracy.py") --budget $Budget --title $Budget
Pop-Location
Write-Host "Done."
