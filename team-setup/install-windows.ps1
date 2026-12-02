param([string]$Repository)
$ErrorActionPreference = 'Stop'
$market = 'research-delivery-team'
$plugin = 'research-report-delivery'

function Get-RepoUrl([string]$Value) {
    if ($Value.Trim() -notmatch '^(?:https://github\.com/)?([A-Za-z0-9-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?/?$') {
        throw 'Enter a GitHub owner/repo or an HTTPS github.com repository URL.'
    }
    $ownerName = $Matches[1]
    $repoName = $Matches[2]
    if ($repoName -in '.', '..') { throw 'Invalid GitHub repository name.' }
    return "https://github.com/$ownerName/$repoName.git"
}

function Run-Checked([string]$File, [string[]]$Arguments) {
    $result = & $File @Arguments
    if ($LASTEXITCODE -ne 0) { throw "$File failed (exit $LASTEXITCODE)." }
    return $result
}

function Quote-PowerShell([string]$Value) {
    return "'" + $Value.Replace("'", "''") + "'"
}

if (-not $Repository) { $Repository = Read-Host 'Team GitHub repository (owner/repo)' }
$source = Get-RepoUrl $Repository
$cmd = Get-Command codex.exe,codex.cmd -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $cmd) { throw 'Install or update the official Codex CLI, add it to PATH, and reopen PowerShell.' }
$codex = $cmd.Source
$git = (Get-Command git.exe -CommandType Application).Source
Run-Checked $codex @('plugin','marketplace','upgrade','--help') | Out-Null
$identity = [System.Security.Principal.WindowsIdentity]::GetCurrent()
$taskName = "Codex research-delivery-team $($identity.User.Value)"
$description = 'Refresh the research-delivery-team marketplace for this user.'
$powerShell = "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe"
# The scheduled action contains only local paths and the official upgrade command.
$lines = @('$env:GIT_TERMINAL_PROMPT=''0''', '$env:GCM_INTERACTIVE=''Never''')
if ($env:CODEX_HOME) {
    $lines += '$env:CODEX_HOME=' + (Quote-PowerShell ([IO.Path]::GetFullPath($env:CODEX_HOME)))
}
$binDirs = @((Split-Path $git), (Split-Path $codex))
$node = Get-Command node.exe -ErrorAction SilentlyContinue
if ($node) { $binDirs += Split-Path $node.Source }
$lines += '$env:Path=' + (Quote-PowerShell (($binDirs -join ';') + ';')) + '+$env:Path'
$lines += '& ' + (Quote-PowerShell $codex) + ' plugin marketplace upgrade research-delivery-team'
$lines += 'exit $LASTEXITCODE'
$taskArgs = '-NoProfile -NonInteractive -Command "' + ($lines -join '; ') + '"'
$action = New-ScheduledTaskAction -Execute $powerShell -Argument $taskArgs -WorkingDirectory $env:USERPROFILE
$old = Get-ScheduledTask -TaskName $taskName -TaskPath '\' -ErrorAction SilentlyContinue
if ($old -and ($old.Description -ne $description -or $old.Actions.Count -ne 1 -or
    $old.Actions[0].Execute -ne $action.Execute -or $old.Actions[0].Arguments -cne $action.Arguments -or
    $old.Actions[0].WorkingDirectory -ne $action.WorkingDirectory)) {
    throw 'An existing task has different settings. Check it in Task Scheduler before continuing.'
}

$env:GIT_TERMINAL_PROMPT = '0'
$env:GCM_INTERACTIVE = 'Never'
$tempRepo = Join-Path ([IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
Push-Location $env:USERPROFILE
try {
    Run-Checked $codex @('login','status') | Out-Null
    $catalog = (Run-Checked $codex @('plugin','marketplace','list','--json') | Out-String | ConvertFrom-Json)
    if ($null -eq $catalog.marketplaces) { throw 'Unexpected Codex marketplace list format.' }
    foreach ($entry in $catalog.marketplaces) {
        if ($entry.name -eq $market) {
            $origin = $entry.marketplaceSource
            if ($origin.sourceType -ne 'git' -or (Get-RepoUrl $origin.source) -ne $source) {
                throw 'Another source already uses the team marketplace name. Contact the maintainer.'
            }
        }
    }
    New-Item -Path $tempRepo -ItemType Directory | Out-Null
    try {
        Run-Checked $git @('clone','--quiet','--depth=1','--no-checkout','--single-branch','--branch','main',$source,$tempRepo) | Out-Null
        $manifest = (Run-Checked $git @('-C',$tempRepo,'show','HEAD:.agents/plugins/marketplace.json') | Out-String | ConvertFrom-Json)
        if ($manifest.name -ne $market -or $plugin -notin $manifest.plugins.name) {
            throw 'The main branch does not declare the expected team marketplace and plugin.'
        }
    } finally {
        Remove-Item -LiteralPath $tempRepo -Force -Recurse
    }
    $added = (Run-Checked $codex @('plugin','marketplace','add',$source,'--ref','main','--json') | Out-String | ConvertFrom-Json)
    if ($added.marketplaceName -ne $market) { throw 'Unexpected marketplace name returned by Codex.' }
    Run-Checked $codex @('plugin','add',"$plugin@$market",'--json') | Out-Null
    if (-not $old) {
        $triggers = @((New-ScheduledTaskTrigger -AtLogOn -User $identity.Name),
                      (New-ScheduledTaskTrigger -Daily -At '10:00'))
        $principal = New-ScheduledTaskPrincipal -UserId $identity.Name -LogonType Interactive -RunLevel Limited
        $settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 30)
        Register-ScheduledTask -TaskName $taskName -TaskPath '\' -Description $description -Action $action -Trigger $triggers -Principal $principal -Settings $settings | Out-Null
    } elseif ($old.State -eq 'Disabled') {
        throw 'The existing task is disabled. Enable the team task in Task Scheduler to resume updates.'
    }
    Write-Host 'Installed. Open a new Codex chat. Updates run at login and daily at 10:00 while signed in.'
} finally {
    Pop-Location
}
