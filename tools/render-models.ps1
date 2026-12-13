param([string]$BrowserPath = '', [string]$MermaidCli = '', [string]$OutputDirectory = '')
$ErrorActionPreference = 'Stop'
$project = Split-Path $PSScriptRoot -Parent
$cli = Join-Path $project 'node_modules/@mermaid-js/mermaid-cli/src/cli.js'
if ($MermaidCli) { $cli = $MermaidCli }
if (!(Test-Path -LiteralPath $cli)) { throw 'Run npm install --no-save @mermaid-js/mermaid-cli@12.0.0 first.' }
$renderOptions = @()
$renderConfig = $null
try {
    if ($BrowserPath) {
        $renderConfig = [System.IO.Path]::GetTempFileName()
        @{executablePath=$BrowserPath;headless=$true;pipe=$true} | ConvertTo-Json | Set-Content -LiteralPath $renderConfig -Encoding utf8
        $renderOptions = @('-p', $renderConfig)
    }
    $sources = @(Get-ChildItem -LiteralPath (Join-Path $project 'model') -Filter '*.mmd')
    foreach ($taskDir in Get-ChildItem -LiteralPath $project -Directory -Filter 'task*') {
        $modelDir = Join-Path $taskDir.FullName 'model'
        if (Test-Path -LiteralPath $modelDir) { $sources += Get-ChildItem -LiteralPath $modelDir -Filter '*.mmd' }
    }
    foreach ($source in $sources) {
        $target = [System.IO.Path]::ChangeExtension($source.FullName, '.svg')
        if ($OutputDirectory) {
            $relative = $source.FullName.Substring($project.Length).TrimStart('\', '/')
            $target = Join-Path $OutputDirectory ([System.IO.Path]::ChangeExtension($relative, '.svg'))
            New-Item -ItemType Directory -Path (Split-Path $target -Parent) -Force | Out-Null
        }
        & node $cli -i $source.FullName -o $target -c (Join-Path $project 'model/mermaid-config.json') @renderOptions
        if ($LASTEXITCODE -ne 0) { throw "Render failed: $($source.Name)" }
    }
} finally {
    if ($renderConfig) { Remove-Item -LiteralPath $renderConfig }
}
