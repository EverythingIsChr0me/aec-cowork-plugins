<#
.SYNOPSIS
  Build AEC Cowork Suite family packages (wrapper over scripts\build.py).
.EXAMPLE
  pwsh -File .\scripts\build.ps1 -Plugin project-delivery -Profile <firm>
  pwsh -File .\scripts\build.ps1 -All -Profile <firm>
  pwsh -File .\scripts\build.ps1 -All -Profile default -NoZip
#>
[CmdletBinding()]
param(
    [string[]]$Plugin = @(),
    [switch]$All,
    [ValidateSet('pilot', 'roadmap', 'full')][string]$Scope,
    [string]$Profile = 'default',
    [switch]$NoZip
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$py = Get-Command python -ErrorAction SilentlyContinue
if (-not $py) { throw 'python is required (see requirements.txt)' }
$argList = @((Join-Path $root 'scripts\build.py'), '--profile', $Profile)
if ($All) { $argList += '--all' }
if ($Scope) { $argList += @('--scope', $Scope) }
foreach ($p in $Plugin) { $argList += @('--plugin', $p) }
if ($NoZip) { $argList += '--no-zip' }
$env:PYTHONIOENCODING = 'utf-8'
& $py.Source @argList
exit $LASTEXITCODE
