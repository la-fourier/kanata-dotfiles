# kanata.ps1 – Wrapper für Windows (PowerShell 5.1 oder 7+). Linux/macOS: ./kanata
#
#   .\kanata.ps1 install [-Variante gui]  Kanata (winIOv2, ohne Interception) laden und prüfen
#   .\kanata.ps1 update                   git pull --ff-only, danach neu installieren
#   .\kanata.ps1 start [profil]           Profil prüfen und Kanata MANUELL starten (Strg+C beendet)
#   .\kanata.ps1 start -Check [profil]    nur prüfen
#   .\kanata.ps1 list                     Profile anzeigen (kanata --list gibt es unter Windows i. d. R. nicht)
#   .\kanata.ps1 path                     Pfade ausgeben
#
# Umgebungsvariablen: KANATA_PROFILE, KANATA_VERSION (z. B. v1.12.0), KANATA_VARIANT=cmd_allowed, KANATA_BIN, KANATA_PORT
# Standardprofil pro Rechner: Datei %APPDATA%\kanata-dotfiles\profil (eine Zeile mit dem Profilnamen)
#
# Falls Skriptausführung gesperrt ist:  powershell -ExecutionPolicy Bypass -File .\kanata.ps1 start
# Es wird nichts als Dienst/Autostart eingerichtet. Dieses Skript wurde NICHT unter Windows getestet.

[CmdletBinding()]
param(
    [Parameter(Position = 0)][string]$Befehl = 'help',
    [Parameter(Position = 1)][string]$Profil = '',
    [switch]$Check,
    [ValidateSet('tty', 'gui')][string]$Variante = 'tty'
)
$ErrorActionPreference = 'Stop'

$Repo       = $PSScriptRoot
$ProfileDir = Join-Path $Repo 'konfig\kanata\profile'
$DataDir    = Join-Path $env:LOCALAPPDATA 'kanata-dotfiles'
$BinDir     = Join-Path $DataDir 'bin'
$OwnBin     = Join-Path $BinDir 'kanata.exe'
$StdFile    = Join-Path $env:APPDATA 'kanata-dotfiles\profil'
$DefaultProfile = 'jhns-noted'
$GhRepo     = 'jtroo/kanata'
$UA         = 'kanata-dotfiles-installer'

function Fehler($msg) { Write-Error "Fehler: $msg" -ErrorAction Continue; exit 1 }
function Info($msg)   { Write-Host "* $msg" }

function Test-Name($n) { return ($n -match '^[A-Za-z0-9_-]+$') }

function Get-Arch {
    switch ($env:PROCESSOR_ARCHITECTURE) {
        'AMD64' { return 'x64' }
        'ARM64' { return 'arm64' }
        default { Fehler "Nicht unterstützte Architektur: $($env:PROCESSOR_ARCHITECTURE)" }
    }
}

function Find-Bin {
    if ($env:KANATA_BIN) {
        if (-not (Test-Path -LiteralPath $env:KANATA_BIN)) { Fehler "KANATA_BIN existiert nicht: $($env:KANATA_BIN)" }
        return $env:KANATA_BIN
    }
    if (Test-Path -LiteralPath $OwnBin) { return $OwnBin }
    return $null
}

function Get-StdProfile {
    $p = $env:KANATA_PROFILE
    if (-not $p -and (Test-Path -LiteralPath $StdFile)) { $p = ((Get-Content -LiteralPath $StdFile -TotalCount 1) -as [string]).Trim() }
    if (-not $p) { $p = $DefaultProfile }
    return $p
}

function Get-ProfileFile($n) {
    if (-not (Test-Name $n)) { Fehler "Ungültiger Profilname '$n' (erlaubt: Buchstaben, Ziffern, _ und -)." }
    $f = Join-Path $ProfileDir "$n.kbd"
    if (-not (Test-Path -LiteralPath $f)) {
        $v = (Get-ChildItem -LiteralPath $ProfileDir -Filter *.kbd | ForEach-Object { $_.BaseName }) -join ' '
        Fehler "Profil '$n' nicht gefunden. Vorhanden: $v"
    }
    return $f
}

function Install-Kanata {
    $arch = Get-Arch
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    $tag = $env:KANATA_VERSION
    if (-not $tag) {
        try {
            $rel = Invoke-RestMethod -UserAgent $UA -Uri "https://api.github.com/repos/$GhRepo/releases/latest"
            $tag = $rel.tag_name
        } catch { Fehler "GitHub-API nicht erreichbar. Alternativ KANATA_VERSION=v1.x.y setzen. ($_)" }
    }
    if ($tag -notmatch '^v[0-9A-Za-z._-]+$') { Fehler "Ungültiger Release-Tag '$tag' (erwartet z. B. v1.12.0)." }

    # winIOv2 (Standard, ohne Interception-Treiber); wintercept wird bewusst NICHT verwendet.
    $cmd = ''
    if ($env:KANATA_VARIANT -eq 'cmd_allowed') { $cmd = 'cmd_allowed_' }
    $asset  = "windows-binaries-$arch.zip"
    $member = "kanata_windows_${Variante}_winIOv2_${cmd}${arch}.exe"

    $tmp = Join-Path ([IO.Path]::GetTempPath()) ("kanata-dotfiles-" + [Guid]::NewGuid().ToString('N'))
    New-Item -ItemType Directory -Path $tmp | Out-Null
    try {
        $base = "https://github.com/$GhRepo/releases/download/$tag"
        Info "Lade $asset ($tag) …"
        $zip = Join-Path $tmp $asset
        try { Invoke-WebRequest -UserAgent $UA -Uri "$base/$asset" -OutFile $zip -UseBasicParsing }
        catch { Fehler "Download fehlgeschlagen: $base/$asset ($_)" }

        $sums = Join-Path $tmp 'sha256sums'
        $haveSums = $true
        try { Invoke-WebRequest -UserAgent $UA -Uri "$base/sha256sums" -OutFile $sums -UseBasicParsing } catch { $haveSums = $false }
        if ($haveSums) {
            $zeile = Get-Content -LiteralPath $sums | Where-Object { $_ -match ("\s\*?" + [regex]::Escape($asset) + "$") } | Select-Object -First 1
            if (-not $zeile) { Fehler "$asset steht nicht in sha256sums." }
            $soll = ($zeile -split '\s+')[0].ToLower()
            $ist  = (Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash.ToLower()
            if ($soll -ne $ist) { Fehler "Prüfsumme stimmt NICHT (erwartet $soll, erhalten $ist). Abbruch." }
            Info 'SHA-256 geprüft (Prüfsumme stammt vom selben Release: schützt vor Übertragungsfehlern, nicht vor einem kompromittierten Release).'
        } else {
            Write-Warning 'Keine sha256sums-Datei im Release - Download ist UNGEPRÜFT.'
        }

        # Nur den gewählten Eintrag lesen (kein Expand-Archive → kein Pfad-Traversal).
        Add-Type -AssemblyName System.IO.Compression.FileSystem
        $za = [IO.Compression.ZipFile]::OpenRead($zip)
        try {
            $e = $za.Entries | Where-Object { $_.FullName -ceq $member } | Select-Object -First 1
            if (-not $e) { Fehler "$member nicht im Archiv. Enthalten: $(($za.Entries | ForEach-Object { $_.FullName }) -join ', ')" }
            New-Item -ItemType Directory -Force -Path $BinDir | Out-Null
            $neu = Join-Path $tmp 'kanata.neu'
            $in = $e.Open(); $out = [IO.File]::Create($neu)
            try { $in.CopyTo($out) } finally { $out.Dispose(); $in.Dispose() }
        } finally { $za.Dispose() }
        Move-Item -LiteralPath $neu -Destination $OwnBin -Force
        Set-Content -LiteralPath (Join-Path $DataDir 'version') -Value "$tag $member"
        Info "Installiert: $OwnBin"
    } finally {
        Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue
    }
}

function Start-Kanata {
    $name = $Profil; if (-not $name) { $name = Get-StdProfile }
    $file = Get-ProfileFile $name
    $bin = Find-Bin
    if (-not $bin) { Fehler 'Kein Kanata gefunden. Zuerst: .\kanata.ps1 install' }

    # Arbeitskopie ohne einzeilige Linux-only-Optionen (linux-dev, linux-unicode-termination, ...).
    $tmp = Join-Path ([IO.Path]::GetTempPath()) ("kanata-dotfiles-" + [Guid]::NewGuid().ToString('N'))
    New-Item -ItemType Directory -Path $tmp | Out-Null
    try {
        $cfg = Join-Path $tmp 'aktiv.kbd'
        $zeilen = Get-Content -LiteralPath $file -Encoding UTF8 | Where-Object { $_ -notmatch '^\s*linux-[a-z0-9-]+\s+[^(]*$' }
        [IO.File]::WriteAllLines($cfg, [string[]]$zeilen, (New-Object Text.UTF8Encoding($false)))

        Info "Profil: $name   Kanata: $bin"
        & $bin --check --no-wait --cfg $cfg
        if ($LASTEXITCODE -ne 0) { Fehler 'Config-Prüfung fehlgeschlagen - Kanata wird NICHT gestartet.' }
        Info 'Config-Prüfung (kanata --check): in Ordnung.'
        if ($Check) { return }

        $kargs = @('--cfg', $cfg)
        if ($env:KANATA_PORT) {
            if ($env:KANATA_PORT -notmatch '^[0-9]{1,5}$') { Fehler 'KANATA_PORT ungültig.' }
            $kargs += @('--port', $env:KANATA_PORT)
        }
        Write-Host 'Starte Kanata. Beenden: Strg+C   (Notausstieg: linke Strg + Leertaste + Esc gleichzeitig)'
        & $bin @kargs
    } finally {
        Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue
    }
}

function Update-Repo {
    $git = Get-Command git -ErrorAction SilentlyContinue
    if (-not $git) { Write-Warning 'git nicht gefunden - Dateien-Update übersprungen.' }
    else {
        $remotes = & git -C $Repo remote 2>$null
        if ($LASTEXITCODE -ne 0) { Write-Warning 'Kein Git-Repository - Update der Dateien übersprungen.' }
        elseif (-not $remotes) { Write-Warning 'Kein Git-Remote eingerichtet - git pull übersprungen.' }
        else {
            & git -C $Repo pull --ff-only
            if ($LASTEXITCODE -ne 0) { Write-Warning 'git pull --ff-only fehlgeschlagen - bitte manuell lösen.' }
        }
    }
    Install-Kanata
}

switch ($Befehl) {
    'install' { Install-Kanata }
    'update'  { Update-Repo }
    'start'   { Start-Kanata }
    'list'    {
        Write-Host "Profile in ${ProfileDir}:"
        Get-ChildItem -LiteralPath $ProfileDir -Filter *.kbd | ForEach-Object { Write-Host "  $($_.BaseName)" }
        Write-Host "Standardprofil: $(Get-StdProfile)"
        $b = Find-Bin
        if ($b) { Write-Host "`nkanata --list (unter Windows evtl. nicht unterstützt):"; & $b --list 2>&1 | Out-Host }
    }
    'path'    {
        Write-Host "Repo:             $Repo"
        Write-Host "Profile:          $ProfileDir"
        Write-Host "Standardprofil:   $(Get-StdProfile)   (Datei: $StdFile)"
        Write-Host "Eigene Binärdatei: $OwnBin"
        $b = Find-Bin; if ($b) { Write-Host "Verwendet:        $b" } else { Write-Host 'Verwendet:        (keine - .\kanata.ps1 install)' }
    }
    default   { Get-Content -LiteralPath $PSCommandPath -TotalCount 12 | Select-Object -Skip 1 | ForEach-Object { $_ -replace '^# ?', '' } }
}
