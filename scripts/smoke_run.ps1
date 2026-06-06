param(
    [Parameter(Mandatory = $true)]
    [string]$WorkspaceId,

    [string]$QueryRoot = "queries"
)

$ErrorActionPreference = "Stop"

if (-not (Get-Command az -ErrorAction SilentlyContinue)) {
    throw "Azure CLI is required for Sentinel / Log Analytics smoke tests."
}

$queryFiles = Get-ChildItem -Path $QueryRoot -Recurse -Filter *.kql |
    Where-Object { $_.FullName -notmatch "[/\\]_templates[/\\]" -and $_.FullName -notmatch "[/\\](endpoint|network)[/\\]" }

foreach ($queryFile in $queryFiles) {
    Write-Host "Smoke testing $($queryFile.FullName)"
    $queryText = Get-Content -Raw -Path $queryFile.FullName
    az monitor log-analytics query `
        --workspace $WorkspaceId `
        --analytics-query $queryText `
        --timespan P1D `
        --only-show-errors | Out-Null
}

Write-Host "Smoke tests completed for $($queryFiles.Count) Sentinel-compatible query files."
