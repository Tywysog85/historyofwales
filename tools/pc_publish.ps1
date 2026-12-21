# Publishes historyofwales.cymru from this PC to Cloudflare Pages (project "historyofwales", branch main).
# Run by the Windows scheduled task "History of Wales publish" every hour on the hour.
# Stands in for the GitHub Actions deploy while GitHub Actions is blocked on the account.
#
# Each run:
#  1. git fetch origin main. If origin/main is the commit in last-published.txt and the day's
#     nightly upload has already happened, stop ("nothing new").
#     The first run of each day (after 00:00) always rebuilds and uploads, so the
#     "on this day" anniversaries move on even when main has not changed.
#  2. Drops the build's own local edits (src/quiz_weeks.json, src/added.json), then
#     git pull --ff-only origin main (stops if refused, e.g. other local changes to tracked files).
#  3. python build.py with the same settings as tools/cloudflare_build.sh.
#  4. Copies _site to _work\publish\site (so the 19:15 daily-update task, which rebuilds _site,
#     can never change files halfway through an upload), then uploads that copy with wrangler,
#     up to 4 tries.
#  5. On success writes the commit to last-published.txt and pings IndexNow with the pages changed
#     since the last send (tools/indexnow.py --state indexnow-sent.json; no file = every page).
#  6. Every run writes status.json next to this script (what happened, last good upload), and each upload
#     carries version.txt (the commit and time) to the live site, so the hourly check in the project thread
#     (tools/publish_watch.py) can tell Ifan when merged work has not gone live (28 Nov 2026).
#  7. The share pictures (about 6,400) are built into _cards and uploaded to their own free Pages project,
#     historyofwales-cards, before the site (30 Nov 2026: with them inside, the site passed Cloudflare's
#     20,000-files-per-upload limit and the 1 PM publish failed). The project is made on the first run if missing.
#     (wrangler 4.150 needs --force to make a classic Pages project from a script.) A failed cards upload is logged but does not stop the site going up.
#  8. The photos (about 5,900) move out of _site into _photos (tools/split_photos.py rewrites every photo address to
#     https://historyofwales-photos.pages.dev) and go to their own free project, historyofwales-photos, before the
#     site (16 Dec 2026: the site had reached 17,275 files). A failed photos upload STOPS the publish: the pages
#     would point at photos that are not there.
#     Photos are only ever ADDED before the site goes up (robocopy /E, never /MIR), so a photo the new pages no longer
#     use stays in the photos project while the live (older) site may still point at it. Only after the site upload
#     succeeds is the photos copy trimmed to what the new site uses (robocopy /MIR); the trim reaches Cloudflare with
#     the next photos upload, which the then-live site no longer needs (ChatGPT finding on PR 1648, 21 Dec 2026).
# A lock older than 50 minutes is cleared (and its run stopped if it is still hanging), so a killed or
# stuck run can never block later publishes (28 Nov 2026: a run killed at 19:13 blocked 20:00 and 22:00).
# Log: publish.log next to this script (trimmed to stay under ~1 MB).
# Uses Cloudflare login saved by `npx wrangler login` for this Windows user.
# This folder is under _work/, which .git/info/exclude keeps out of git.

$ErrorActionPreference = 'Continue'
$Repo     = 'D:\Website\historyofwales.cymru'
$Python   = 'C:\Users\ifan_\AppData\Local\Programs\Python\Python312\python.exe'
$Here     = $PSScriptRoot
$Log      = Join-Path $Here 'publish.log'
$Lock     = Join-Path $Here 'publish.lock'
$LastFile = Join-Path $Here 'last-published.txt'
$DayFile  = Join-Path $Here 'last-nightly.txt'
$Status   = Join-Path $Here 'status.json'
$Copy     = Join-Path $Here 'site'
$CardCopy = Join-Path $Here 'cards'
$PhotoCopy = Join-Path $Here 'photos'
$Wrangler = 'wrangler@4.150.0'

$env:WRANGLER_SEND_METRICS = 'false'
# build.py prints Welsh letters (e.g. ŷ); a hidden task's output defaults to cp1252 and crashes without this.
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
# Cloudflare API token: saved by the owner as a Windows USER environment variable. Read it from the
# registry-backed user environment so a running scheduled task picks it up without signing out.
# Never printed or logged.
if (-not $env:CLOUDFLARE_API_TOKEN) {
    $t = [Environment]::GetEnvironmentVariable('CLOUDFLARE_API_TOKEN', 'User')
    if ($t) { $env:CLOUDFLARE_API_TOKEN = $t }
    Remove-Variable t -ErrorAction SilentlyContinue
}
$TokenFound = if ($env:CLOUDFLARE_API_TOKEN) { 'yes' } else { 'no' }
$env:SITE_URL        = 'https://historyofwales.cymru/'
$env:GOATCOUNTER     = 'historyofwales'
$env:LEADERBOARD_URL = 'https://historyofwales-quiz.historyofwales.workers.dev'
$env:EMAIL_FORM      = 'https://d28aeba3.sibforms.com/serve/MUIFAPDBYFv6E05HJ9Fc49REwHP6xPF5JvrfH99Y76JelFHFetBwPILzCw1nNHcZ93WkB4n_D-CU6XmIwEcjWdHFzPYuj5Lh9LzADGQZENmqLztJJ9mUtxe_b5oCuqXMoCHtjOiCLR69AEAhha6pzHRz8AneZ19ZGkT1IaNhZgFzHaYswONGHzrWF4mPjPPrbhianGIthb_Xl9MDAQ=='

function Log($msg) { "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  $msg" | Out-File -FilePath $Log -Append -Encoding utf8 }

# status.json: result is ok, nothing-new, failed or skipped; message is in plain words.
function Status($result, $msg, $main) {
    $old = $null
    if (Test-Path $Status) { try { $old = Get-Content $Status -Raw | ConvertFrom-Json } catch { } }
    $o = [ordered]@{
        time = (Get-Date -Format s); result = $result; message = $msg; main = $main
        last_ok_time = $(if ($old) { $old.last_ok_time } else { '' })
        last_ok_commit = $(if ($old) { $old.last_ok_commit } else { '' })
    }
    if ($result -eq 'ok') { $o.last_ok_time = $o.time; $o.last_ok_commit = $main }
    try { $o | ConvertTo-Json | Set-Content $Status -Encoding utf8 } catch { }
}

# Keep the log under ~1 MB: when it passes that, keep the newest 3000 lines.
if ((Test-Path $Log) -and (Get-Item $Log).Length -gt 1MB) {
    $keep = Get-Content $Log -Tail 3000
    $keep | Set-Content $Log -Encoding utf8
}

# --- Lock: never two runs at once. A normal run takes 10 to 45 minutes. The lock is left over (stale) when the
# run that made it is gone, or when it is older than 45 minutes (that run is stuck: stop it). Ifan, 8 Dec 2026:
# "make sure that the locks are cleared". ---
if (Test-Path $Lock) {
    $age = (Get-Date) - (Get-Item $Lock).LastWriteTime
    $owner = $null
    $lockPid = 0
    try { $lockPid = [int](((Get-Content $Lock -Raw).Trim() -split ' ')[0]) } catch { }
    if ($lockPid -gt 0) {
        $owner = Get-CimInstance Win32_Process -Filter "ProcessId=$lockPid" -ErrorAction SilentlyContinue |
            Where-Object { $_.Name -like 'powershell*' -or $_.Name -like 'pwsh*' }
    }
    if ($owner -and $age.TotalMinutes -lt 45) {
        Log "Another run holds the lock (started $([int]$age.TotalMinutes) min ago); exiting."
        Status 'skipped' "Another publish was still running (started $([int]$age.TotalMinutes) min ago)." ''
        exit 0
    }
    if ($owner) {
        Log "Stopping a stuck run (process $lockPid, started $([int]$age.TotalMinutes) min ago)."
        Stop-Process -Id $lockPid -Force -ErrorAction SilentlyContinue
        Start-Sleep -Seconds 5
    }
    Log "Removing stale lock (made $([int]$age.TotalMinutes) min ago by a run that is no longer working)."
}
Set-Content $Lock "$PID $(Get-Date -Format s)"

try {
    Log "=== run start === (token found: $TokenFound)"
    Set-Location $Repo

    # Wait (up to 30 min) if the daily-update task is pulling/building right now.
    for ($w = 0; $w -lt 30; $w++) {
        $daily = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" |
            Where-Object { $_.CommandLine -like '*update-historyofwales.ps1*' }
        if (-not $daily) { break }
        if ($w -eq 0) { Log 'Daily-update task is running; waiting for it to finish.' }
        Start-Sleep -Seconds 60
    }

    # A run that dies mid-pull leaves git's own lock and a half-updated copy (8 Dec 2026: the 15:00 run died, leaving
    # .git\index.lock and 47 half-written files, so the next pull was refused). Clear the lock if no git is running.
    $gitLock = Join-Path $Repo '.git\index.lock'
    if ((Test-Path $gitLock) -and -not (Get-Process git -ErrorAction SilentlyContinue)) {
        Remove-Item $gitLock -Force
        Log 'Removed a stale git lock (.git\index.lock) left by a run that stopped.'
    }

    $fetch = git fetch origin main 2>&1
    if ($LASTEXITCODE -ne 0) { Log "git fetch failed: $($fetch -join ' | ')"; Status 'failed' 'Could not reach GitHub to get the latest work.' ''; return }
    $remote = (git rev-parse origin/main).Trim()

    # This copy only ever mirrors main (threads work in their own copies under _work). Any changed tracked file is
    # left over from a stopped update: put the copy back to main and carry on.
    git checkout -- src/quiz_weeks.json src/added.json src/short_reads_known.txt 2>&1 | Out-Null
    $dirty = @(git status --porcelain --untracked-files=no 2>$null)
    if ($dirty.Count -gt 0) {
        Log "Repairing the PC copy: $($dirty.Count) changed file(s) left over ($((($dirty | Select-Object -First 5) -join '; ').Trim())); resetting to main."
        git reset --hard origin/main 2>&1 | Out-Null
    }
    $last   = if (Test-Path $LastFile) { (Get-Content $LastFile -Raw).Trim() } else { '' }
    $today  = Get-Date -Format 'yyyy-MM-dd'
    $doneToday = (Test-Path $DayFile) -and ((Get-Content $DayFile -Raw).Trim() -eq $today)

    if ($remote -eq $last -and $doneToday) { Log "Nothing new (main is $($remote.Substring(0,8)), already published)."; Status 'nothing-new' 'Nothing new to publish.' $remote; return }
    $reason = if ($remote -ne $last) { "main is at $($remote.Substring(0,8)), last published $(if ($last) { $last.Substring(0,8) } else { 'none' })" } else { 'first run of the day (anniversaries move on)' }
    Log "Publishing: $reason."

    # The build writes src/quiz_weeks.json (new quiz weeks) and src/added.json; threads commit the same
    # changes to main, so a local copy only blocks the pull (23 Nov 2026: 3 publishes missed). Drop them first.
    # src/short_reads_known.txt too: the build prunes it and rewrites it with CRLF (23 Nov 2026, 13:14 publish blocked).
    git checkout -- src/quiz_weeks.json src/added.json src/short_reads_known.txt 2>&1 | Out-Null
    $pull = git pull --ff-only origin main 2>&1
    if ($LASTEXITCODE -ne 0) {
        # e.g. new files from a stopped update stand in the way: put the copy straight onto main instead.
        Log "git pull refused ($((($pull | Select-Object -First 3) -join ' | ').Trim())); repairing: resetting the PC copy to main."
        git reset --hard origin/main 2>&1 | Out-Null
        if ($LASTEXITCODE -ne 0 -or (git rev-parse HEAD).Trim() -ne $remote) { Log 'Repair failed; not publishing.'; Status 'failed' 'The PC copy would not update from GitHub, even after a repair.' $remote; return }
    }
    $head = (git rev-parse HEAD).Trim()

    $build = & $Python build.py 2>&1
    $lastLine = ($build | Select-Object -Last 1) -as [string]
    if ($LASTEXITCODE -ne 0 -or $lastLine -notmatch '^Built \d+ pages') {
        Log "Build FAILED (exit $LASTEXITCODE): $(($build | Select-Object -Last 15) -join ' | ')"
        Status 'failed' "The build stopped: $lastLine" $head; return
    }
    Log "Build OK: $lastLine"

    # The photos to their own project first (step 8), so the pages that point at them find them.
    if (Test-Path "$Repo\tools\split_photos.py") {
        $split = & $Python tools/split_photos.py 2>&1
        if ($LASTEXITCODE -ne 0) { Log "Photos split FAILED: $(($split | Select-Object -Last 6) -join ' | ')"; Status 'failed' 'Moving the photos out of the site failed.' $head; return }
        Log "Photos split: $(($split | Select-Object -First 3) -join ' | ')"
        # Add only (/E): never remove a photo before the new site is up (step 8).
        robocopy "$Repo\_photos" $PhotoCopy /E /NFL /NDL /NJH /NJS /NP /R:2 /W:5 | Out-Null
        if ($LASTEXITCODE -ge 8) { Log "Copying _photos failed (robocopy $LASTEXITCODE)."; Status 'failed' 'Copying the photos failed.' $head; return }
        $photosOk = $false
        for ($try = 1; $try -le 4; $try++) {
            $pout = npx --yes $Wrangler pages deploy $PhotoCopy --project-name historyofwales-photos --branch main --commit-dirty=true --commit-hash $head 2>&1 | Out-String
            if ($LASTEXITCODE -eq 0 -and $pout -match 'Deployment complete') { $photosOk = $true; break }
            if ($pout -match 'not found|does not exist|8000007|non-interactive') {
                Log 'Making the Cloudflare Pages project historyofwales-photos (first run).'
                npx --yes $Wrangler pages project create historyofwales-photos --production-branch main --force 2>&1 | Out-Null
                continue
            }
            Start-Sleep -Seconds (20 * $try)
        }
        if (-not $photosOk) {
            Log "Photos upload FAILED, so the site was not uploaded:$((($pout -split "`n") | Where-Object { $_ -match '\S' } | Select-Object -Last 6) -join ' | ')"
            Status 'failed' 'The photos did not upload to their own Cloudflare project, so the site was not published.' $head; return
        }
        Log "Photos uploaded ($((Get-ChildItem $PhotoCopy -Recurse -File).Count) files, historyofwales-photos)."
    }

    # Private copy for the upload.
    robocopy "$Repo\_site" $Copy /MIR /NFL /NDL /NJH /NJS /NP /R:2 /W:5 | Out-Null
    if ($LASTEXITCODE -ge 8) { Log "Copying _site failed (robocopy $LASTEXITCODE)."; Status 'failed' 'Copying the built site failed.' $head; return }
    # version.txt tells the hourly check in the project which commit is live, and when it went up.
    Set-Content (Join-Path $Copy 'version.txt') "$head`n$(Get-Date -Format s)" -Encoding ascii

    # The share pictures first, to their own project, so the pages that point at them find them (step 7).
    $cardNote = ''
    if (Test-Path "$Repo\_cards") {
        robocopy "$Repo\_cards" $CardCopy /MIR /NFL /NDL /NJH /NJS /NP /R:2 /W:5 | Out-Null
        $cardsOk = $false
        for ($try = 1; $try -le 3; $try++) {
            $cout = npx --yes $Wrangler pages deploy $CardCopy --project-name historyofwales-cards --branch main --commit-dirty=true --commit-hash $head 2>&1 | Out-String
            if ($LASTEXITCODE -eq 0 -and $cout -match 'Deployment complete') { $cardsOk = $true; break }
            if ($cout -match 'not found|does not exist|8000007|non-interactive') {
                Log 'Making the Cloudflare Pages project historyofwales-cards (first run).'
                npx --yes $Wrangler pages project create historyofwales-cards --production-branch main --force 2>&1 | Out-Null
                continue
            }
            Start-Sleep -Seconds (20 * $try)
        }
        $nCards = (Get-ChildItem $CardCopy -Recurse -File).Count
        if ($cardsOk) { Log "Share pictures uploaded ($nCards files, historyofwales-cards)." }
        else { $cardNote = ' Share pictures did not upload.'; Log "Share pictures upload FAILED:$((($cout -split "`n") | Where-Object { $_ -match '\S' } | Select-Object -Last 6) -join ' | ')" }
    }
    $nSite = (Get-ChildItem $Copy -Recurse -File).Count
    Log "Files in the site upload: $nSite (Cloudflare's limit is 20,000)."

    $ok = $false
    $waits = 0, 20, 40, 60
    for ($try = 1; $try -le 4; $try++) {
        if ($waits[$try - 1] -gt 0) { Start-Sleep -Seconds $waits[$try - 1] }
        $out = npx --yes $Wrangler pages deploy $Copy --project-name historyofwales --branch main --commit-dirty=true --commit-hash $head 2>&1 | Out-String
        if ($LASTEXITCODE -eq 0 -and $out -match 'Deployment complete') {
            $url = ([regex]::Match($out, 'https://[a-z0-9]+\.historyofwales\.pages\.dev')).Value
            Log "Uploaded $($head.Substring(0,8)) on try $try. $url"
            $ok = $true; break
        }
        if ($out -match 'not authenticated|wrangler login|Authentication error|expired') {
            Log 'Upload FAILED: Cloudflare login has expired or is missing. Run "npx wrangler login" on this PC (or set CLOUDFLARE_API_TOKEN).'
            Status 'failed' 'Cloudflare refused the upload: its sign-in on the PC has expired.' $head
            return
        }
        Log "Upload try $try failed:$((($out -split "`n") | Where-Object { $_ -match '\S' } | Select-Object -Last 6) -join ' | ')"
    }
    if (-not $ok) { Log 'Upload FAILED after 4 tries.'; Status 'failed' 'The upload to Cloudflare failed 4 times.' $head; return }
    Status 'ok' "Published $($head.Substring(0,8)).$cardNote" $head
    # The new site is live: now trim the photos copy to the photos it uses (step 8); Cloudflare gets the trim next run.
    if (Test-Path "$Repo\_photos") {
        robocopy "$Repo\_photos" $PhotoCopy /MIR /NFL /NDL /NJH /NJS /NP /R:2 /W:5 | Out-Null
        if ($LASTEXITCODE -ge 8) { Log "Trimming the photos copy failed (robocopy $LASTEXITCODE); the old photos stay until next time." }
    }

    Set-Content $LastFile $head
    Set-Content $DayFile $today
    # IndexNow (Bing, Yandex, Seznam, Naver, Yep): send only pages changed since the last good send.
    # indexnow-sent.json (next to this script) keeps what was sent; delete it to send every page again.
    $ix = & $Python tools/indexnow.py https://historyofwales.cymru/ --state (Join-Path $Here 'indexnow-sent.json') 2>&1
    Log "IndexNow: $(($ix | Where-Object { $_ -match '\S' }) -join ' | ')"
}
catch { Log "Error: $_"; Status 'failed' "The publish stopped with an error: $_" '' }
finally {
    Remove-Item $Lock -Force -ErrorAction SilentlyContinue
    Log '=== run end ==='
}
