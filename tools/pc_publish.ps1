# Publishes historyofwales.cymru from this PC to Cloudflare Pages (project "historyofwales", branch main).
# Run by the Windows scheduled task "History of Wales publish" every hour on the hour.
# Stands in for the GitHub Actions deploy while GitHub Actions is blocked on the account.
#
# Each run:
#  1. git fetch origin main. If origin/main is the commit in last-published.txt and the day's
#     nightly upload has already happened, stop ("nothing new").
#     The first run of each day (after 00:00) always rebuilds and uploads, so the
#     "on this day" anniversaries move on even when main has not changed.
#  2. Puts this copy exactly on main (Reset-ToMain, 23 Dec 2026). Whatever differs is copied first: the lists the build
#     writes itself (Test-Generated) quietly, keeping the newest 20 copies; anything else counts as a change made by
#     hand, is never deleted, and is named in the log. If a change by hand cannot be copied, nothing is reset and
#     the run stops and says so.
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

# The files the build and the tools write by themselves; every other changed file is a change made by hand (Ifan's
# list, 22 Dec 2026, item 41).
$Generated = 'src/quiz_weeks.json', 'src/added.json', 'src/short_reads_known.txt', 'src/page_keep.tsv',
    'src/page_keep_ids.tsv', 'src/page_keep_ok.txt', 'src/event_addresses.tsv', 'src/woven_topups.tsv'
function Test-Generated($file) { $Generated -contains $file }

# Copies what a reset would throw away, next to this script. True when everything is safe.
#   saved-changes-<time>-generated.patch   only the build's own lists (the newest 20 are kept)
#   saved-changes-<time>-by-hand.patch     anything else (never deleted); put back with: git apply <file>
#   saved-files-<time>\                    new files that main also has, which a reset would write over
#   branch saved-<time>                    commits made here that main does not have
# git writes the patch itself (--output), so Welsh letters and line endings are kept exactly.
function Save-Changes {
    $stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
    $ok = $true
    git update-index -q --refresh 2>&1 | Out-Null   # a file only touched, not changed, does not count
    $files = @(git -c core.quotepath=false diff --name-only HEAD 2>$null | Where-Object { $_ })
    $hand = @($files | Where-Object { -not (Test-Generated $_) })
    if ($files.Count -gt 0) {
        $kind = if ($hand.Count -gt 0) { 'by-hand' } else { 'generated' }
        $f = Join-Path $Here "saved-changes-$stamp-$kind.patch"
        git diff --binary --output="$f" HEAD 2>&1 | Out-Null
        $good = ($LASTEXITCODE -eq 0) -and (Test-Path $f) -and ((Get-Item $f).Length -gt 0)
        if ($good) {
            if ($hand.Count -gt 0) { Log "CHANGED BY HAND in the PC copy: $($hand.Count) file(s) ($(($hand | Select-Object -First 5) -join ', ')). Kept as $f (put back with: git apply)." }
            else { Log "The build's own lists had changed ($($files -join ', ')); a copy is in $f." }
        } else {
            Log "Could not keep a copy of $($files.Count) changed file(s) ($(($files | Select-Object -First 5) -join ', '))."
            if ($hand.Count -gt 0) { $ok = $false }
        }
    }
    $onMain = @{}
    $new = @(git -c core.quotepath=false ls-files --others --exclude-standard 2>$null | Where-Object { $_ })
    if ($new.Count -gt 0) {
        git -c core.quotepath=false ls-tree -r --name-only origin/main 2>$null | ForEach-Object { $onMain[$_] = $true }
        $clash = @($new | Where-Object { $onMain.ContainsKey($_) })
        foreach ($n in $clash) {
            $to = Join-Path (Join-Path $Here "saved-files-$stamp") $n
            try {
                New-Item -ItemType Directory -Force (Split-Path $to) -ErrorAction Stop | Out-Null
                Copy-Item -LiteralPath (Join-Path $Repo $n) $to -ErrorAction Stop
            } catch { Log "Could not keep a copy of $n."; $ok = $false }
        }
        if ($clash.Count -gt 0 -and $ok) { Log "Kept $($clash.Count) new file(s) that main also has in saved-files-$stamp." }
    }
    $ahead = @(git rev-list origin/main..HEAD 2>$null | Where-Object { $_ })
    if ($ahead.Count -gt 0) {
        git branch "saved-$stamp" HEAD 2>&1 | Out-Null
        if ($LASTEXITCODE -eq 0) { Log "Kept $($ahead.Count) commit(s) made on the PC copy as the branch saved-$stamp." }
        else { Log "Could not keep $($ahead.Count) commit(s) made on the PC copy."; $ok = $false }
    }
    Get-ChildItem $Here -Filter 'saved-changes-*-generated.patch' -ErrorAction SilentlyContinue |
        Sort-Object Name -Descending | Select-Object -Skip 20 | Remove-Item -Force -ErrorAction SilentlyContinue
    return $ok
}

# Puts the PC copy exactly on origin/main, with copies first. True when it is there.
function Reset-ToMain {
    if (-not (Save-Changes)) { return $false }
    git reset --hard origin/main 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) { return $false }
    return ((git rev-parse HEAD).Trim() -eq (git rev-parse origin/main).Trim())
}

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

# --- Lock: never two runs at once (audit 21 Dec 2026, replacing the lock file and its 45-minute kill). Windows itself
# holds a named mutex for this run and frees it the moment the run ends, even if it crashes, so a lock can never be
# left over, and only the run that holds it can let it go. A run still going is never stopped, however long it takes:
# the next run just waits its turn (an hour later), and says how long the other has been going. publish.lock is kept
# only as a note of who holds the mutex and since when (for the log and for people looking). ---
$CardsPending = Join-Path $Here 'cards-pending.txt'
$Mutex = New-Object System.Threading.Mutex($false, 'Global\HistoryOfWalesPublish')
$HaveLock = $false
try { $HaveLock = $Mutex.WaitOne(0) }
catch [System.Threading.AbandonedMutexException] { $HaveLock = $true; Log 'The last run stopped without letting go of the lock; Windows passed it on to this run.' }
if (-not $HaveLock) {
    $since = ''
    try { $since = ((Get-Content $Lock -Raw).Trim() -split ' ')[1] } catch { }
    $mins = 0
    try { $mins = [int]((Get-Date) - [datetime]$since).TotalMinutes } catch { }
    $note = if ($mins -ge 120) { " It has been going $mins minutes, which is longer than usual: look at publish.log." } else { '' }
    Log "Another run holds the lock (started $mins min ago); this run waits for the next hour.$note"
    Status 'skipped' "Another publish was still running (started $mins min ago).$note" ''
    $Mutex.Dispose()
    exit 0
}
Set-Content $Lock "$PID $(Get-Date -Format s)"

try {
    Log "=== run start === (token found: $TokenFound)"
    Set-Location $Repo

    # Wait (up to 30 min) if the daily-update task is pulling/building right now. If it is still going after that,
    # do not touch the same folder at the same time: skip this hour and say why (audit 21 Dec 2026).
    $daily = $null
    for ($w = 0; $w -lt 31; $w++) {
        $daily = Get-CimInstance Win32_Process -Filter "Name='powershell.exe' OR Name='pwsh.exe'" |
            Where-Object { $_.CommandLine -like '*update-historyofwales.ps1*' }
        if (-not $daily -or $w -eq 30) { break }
        if ($w -eq 0) { Log 'Daily-update task is running; waiting for it to finish.' }
        Start-Sleep -Seconds 60
    }
    if ($daily) {
        Log 'Daily-update task is still running after 30 minutes; not publishing this hour, so the two never change the same folder together.'
        Status 'skipped' 'The daily update was still running after 30 minutes, so this publish waited for the next hour.' ''
        return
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

    $last   = if (Test-Path $LastFile) { (Get-Content $LastFile -Raw).Trim() } else { '' }
    $today  = Get-Date -Format 'yyyy-MM-dd'
    $doneToday = (Test-Path $DayFile) -and ((Get-Content $DayFile -Raw).Trim() -eq $today)

    if ($remote -eq $last -and $doneToday) {
        # Share pictures that failed last time are tried again, even with nothing new on main (audit 21 Dec 2026).
        if ((Test-Path $CardsPending) -and (Test-Path $CardCopy)) {
            $pend = (Get-Content $CardsPending -Raw).Trim()
            Log "Nothing new on main, but the share pictures of $($pend.Substring(0, [Math]::Min(8, $pend.Length))) did not upload last time: trying them again."
            $cout = npx --yes $Wrangler pages deploy $CardCopy --project-name historyofwales-cards --branch main --commit-dirty=true --commit-hash $remote 2>&1 | Out-String
            if ($LASTEXITCODE -eq 0 -and $cout -match 'Deployment complete') {
                Remove-Item $CardsPending -Force -ErrorAction SilentlyContinue
                Log 'Share pictures uploaded on the retry.'
                Status 'ok' "Published $($remote.Substring(0,8)) (share pictures uploaded on a retry)." $remote
            } else {
                Log "Share pictures retry FAILED:$((($cout -split "`n") | Where-Object { $_ -match '\S' } | Select-Object -Last 6) -join ' | ')"
                Status 'partial' 'The site is published, but its share pictures still did not upload; trying again next hour.' $remote
            }
            return
        }
        Log "Nothing new (main is $($remote.Substring(0,8)), already published)."; Status 'nothing-new' 'Nothing new to publish.' $remote; return
    }
    $reason = if ($remote -ne $last) { "main is at $($remote.Substring(0,8)), last published $(if ($last) { $last.Substring(0,8) } else { 'none' })" } else { 'first run of the day (anniversaries move on)' }
    Log "Publishing: $reason."

    # This copy only ever mirrors main (threads work in their own copies under _work). Lists the last build wrote, files
    # left over from a stopped update and anything changed by hand are copied first, then the copy goes onto main.
    if (-not (Reset-ToMain)) {
        Log 'The PC copy could not be put on main safely; nothing was reset or published. See the lines above.'
        Status 'failed' 'The PC copy has changes that could not be copied to safety, or would not update from GitHub, so nothing was published.' $remote
        return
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
        # the whole report, Cloudflare's redirect capacity after the split included, for later audits (audit 21 Dec 2026)
        Log "Photos split: $((($split | Where-Object { $_ -match '\S' }) -join ' | '))"
        # Add only (/E): never remove a photo before the new site is up (step 8).
        robocopy "$Repo\_photos" $PhotoCopy /E /NFL /NDL /NJH /NJS /NP /R:2 /W:5 | Out-Null
        if ($LASTEXITCODE -ge 8) { Log "Copying _photos failed (robocopy $LASTEXITCODE)."; Status 'failed' 'Copying the photos failed.' $head; return }
        # The copy also keeps photos the new pages no longer use (step 8), so count what will really be sent.
        $nPhotos = (Get-ChildItem $PhotoCopy -Recurse -File).Count
        if ($nPhotos -gt 19900) { Log "Photos upload has $nPhotos files, over Cloudflare's limit."; Status 'failed' "The photos upload has $nPhotos files, too many for Cloudflare." $head; return }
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
        if ($cardsOk) { Log "Share pictures uploaded ($nCards files, historyofwales-cards)."; Remove-Item $CardsPending -Force -ErrorAction SilentlyContinue }
        else {
            # Never counted as a full success: noted for a retry each hour until they go up (audit 21 Dec 2026).
            $cardNote = ' Share pictures did not upload; they are tried again next hour.'
            Set-Content $CardsPending $head
            Log "Share pictures upload FAILED (kept for a retry):$((($cout -split "`n") | Where-Object { $_ -match '\S' } | Select-Object -Last 6) -join ' | ')"
        }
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
    if (Test-Path $CardsPending) { Status 'partial' "Published $($head.Substring(0,8)), but not completely.$cardNote" $head }
    else { Status 'ok' "Published $($head.Substring(0,8))." $head }
    # The new site is live: now trim the photos copy to the photos it uses (step 8); Cloudflare gets the trim next run.
    if (Test-Path "$Repo\_photos") {
        robocopy "$Repo\_photos" $PhotoCopy /MIR /NFL /NDL /NJH /NJS /NP /R:2 /W:5 | Out-Null
        if ($LASTEXITCODE -ge 8) { Log "Trimming the photos copy failed (robocopy $LASTEXITCODE); the old photos stay until next time." }
    }

    Set-Content $LastFile $head
    Set-Content $DayFile $today
    # IndexNow (Bing, Yandex, Seznam, Naver, Yep): send only pages changed since the last good send.
    # indexnow-sent.json (next to this script) keeps what was sent; delete it to send every page again.
    $ix = & $Python tools/indexnow.py https://historyofwales.cymru/ --state (Join-Path $Here 'indexnow-sent.json') --commit $head 2>&1
    Log "IndexNow: $(($ix | Where-Object { $_ -match '\S' }) -join ' | ')"
}
catch { Log "Error: $_"; Status 'failed' "The publish stopped with an error: $_" '' }
finally {
    # Only this run holds the mutex, so only this run clears the note and lets go (audit 21 Dec 2026).
    Remove-Item $Lock -Force -ErrorAction SilentlyContinue
    try { $Mutex.ReleaseMutex() } catch { }
    $Mutex.Dispose()
    Log '=== run end ==='
}
