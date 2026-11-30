param(
    [Parameter(Mandatory = $true)]
    [string]$ProjectRoot,

    [switch]$Force,

    [ValidateSet("zima-scroll-rod-and-chapter-outline", "zima-write-web-story")]
    [string]$SkillName = "zima-scroll-rod-and-chapter-outline"
)

$ErrorActionPreference = "Stop"

$sourceParent = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$skillRoot = (Get-Item -LiteralPath (Join-Path $sourceParent $SkillName)).FullName
if (-not (Test-Path -LiteralPath (Join-Path $skillRoot "SKILL.md") -PathType Leaf)) {
    throw "Missing source entry in $skillRoot"
}
$project = Get-Item -LiteralPath $ProjectRoot
if (-not $project.PSIsContainer) {
    throw "ProjectRoot must be a directory: $ProjectRoot"
}

$sourcePrefix = $skillRoot + [IO.Path]::DirectorySeparatorChar
$targets = foreach ($client in ".agents", ".claude", ".cursor") {
    if ($SkillName -eq "zima-write-web-story") {
        $legacyTarget = Join-Path $project.FullName "$client/skills/zima-write-web story"
        if (Test-Path -LiteralPath (Join-Path $legacyTarget "SKILL.md") -PathType Leaf) {
            throw "Legacy skill found: $legacyTarget. Back up this installation outside all clients' skills directories and merge any project customizations before retrying."
        }
    }
    $target = Join-Path $project.FullName "$client/skills/$SkillName"
    if ($target.Equals($skillRoot, [StringComparison]::OrdinalIgnoreCase) -or
        $target.StartsWith($sourcePrefix, [StringComparison]::OrdinalIgnoreCase)) {
        throw "The installation target overlaps the source: $target"
    }
    $target
}

foreach ($target in $targets) {
    if ((Test-Path -LiteralPath $target) -and -not $Force) {
        Write-Host "Skip existing: $target (use -Force to overwrite)"
        continue
    }

    [IO.Directory]::CreateDirectory($target) | Out-Null
    foreach ($item in Get-ChildItem -LiteralPath $skillRoot -Force) {
        Copy-Item -Recurse -Force -LiteralPath $item.FullName -Destination $target
    }
    Write-Host "Installed: $target"
}

Write-Host "Done: $SkillName"
