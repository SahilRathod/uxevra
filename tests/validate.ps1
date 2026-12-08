$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $PSScriptRoot
$requiredFiles = @(
  'README.md', 'SRS.md', 'SKILL.md', 'VERSION', 'CHANGELOG.md',
  'core/constitution.md', 'core/autonomy-engine.md', 'core/decision-engine.md',
  'core/module-router.md', 'core/capability-detection.md', 'core/activation-rules.md',
  'adapters/antigravity/README.md', 'adapters/claude/README.md',
  'adapters/chatgpt/README.md', 'adapters/codex/README.md',
  'adapters/universal/README.md'
)

$missing = $requiredFiles | Where-Object { -not (Test-Path (Join-Path $root $_)) }
if ($missing) { throw "Missing required UXEVRA files: $($missing -join ', ')" }

$version = (Get-Content -Raw (Join-Path $root 'VERSION')).Trim()
if ($version -notmatch '^\d+\.\d+\.\d+(?:[-.]?(?:rc|a|b)\.?\d+)?$') {
  throw 'VERSION must use a release identifier such as 1.0.0 or 1.0.0rc1.'
}

$skill = Get-Content -Raw (Join-Path $root 'SKILL.md')
foreach ($reference in @('core/constitution.md', 'core/capability-detection.md', 'core/decision-engine.md', 'core/autonomy-engine.md', 'core/module-router.md')) {
  if ($skill -notmatch [regex]::Escape($reference)) { throw "SKILL.md must reference $reference" }
}

$srs = Get-Content -Raw (Join-Path $root 'SRS.md')
foreach ($phase in 1..12) {
  if ($srs -notmatch "(?m)^\| $phase\.") { throw "SRS.md is missing phase $phase" }
}

Write-Output 'UXEVRA foundation validation passed.'
