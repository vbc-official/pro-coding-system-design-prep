<#
.SYNOPSIS
PowerShell runner for standalone skill repository pro-coding-system-design-prep.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pro-coding-system-design-prep'
)

$ErrorActionPreference = 'Stop'
$SkillId = '478'
$SkillSlug = 'pro-coding-system-design-prep'
$RepoUrl = 'https://github.com/vbc-official/pro-coding-system-design-prep.git'

$RequiredInputs = @(
    @{ Field = 'Target Role & Level'; Detail = 'Target track (e.g., Backend, Full-Stack, ML Infra) and level (Junior, Mid, Senior, Staff).' },
    @{ Field = 'Timeline & Weekly Hours'; Detail = 'Number of weeks until target interview loop and realistic weekly study hours.' },
    @{ Field = 'Current Baseline & Language'; Detail = 'Primary interview programming language and self-assessment on DSA and system design.' },
    @{ Field = 'Target Company Archetype'; Detail = 'Big Tech / FAANG-style, high-growth startup (practical/take-home), or domain-specific.' }
)
$Checklist = @(
    'Week-by-week study schedule tailored to available hours and interview date.',
    'Prioritized coding pattern checklist with representative problem types.',
    'System design 45-minute execution script and core trade-off cheat sheet.',
    'Spaced-repetition error log template ready for daily tracking.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Structured Coding and System Design Interview Preparation Plan'
            Category = 'Career, Productivity & Creator'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
