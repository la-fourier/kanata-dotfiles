# Ein-Befehl-Installation (Windows PowerShell):
#   irm https://raw.githubusercontent.com/la-fourier/kanata-dotfiles/main/get.ps1 | iex
# Holt das Repo nach %USERPROFILE%\kanata-dotfiles und führt .\kanata.ps1 install aus. Kein Autostart.
$ErrorActionPreference = "Stop"
$url = "https://github.com/la-fourier/kanata-dotfiles"
$dir = if ($env:KANATA_DOTFILES_DIR) { $env:KANATA_DOTFILES_DIR } else { Join-Path $env:USERPROFILE "kanata-dotfiles" }

if (Test-Path (Join-Path $dir ".git")) {
    Write-Host "• Repo vorhanden, aktualisiere: $dir"
    git -C $dir pull --ff-only
} elseif ((Test-Path $dir) -and (Get-ChildItem $dir -Force | Select-Object -First 1)) {
    throw "$dir existiert und ist kein Git-Repo."
} elseif (Get-Command git -ErrorAction SilentlyContinue) {
    git clone --depth 1 "$url.git" $dir
    if ($LASTEXITCODE -ne 0) { throw "git clone fehlgeschlagen." }
} else {
    $tmp = Join-Path ([IO.Path]::GetTempPath()) ("kanata-dotfiles-" + [guid]::NewGuid())
    New-Item -ItemType Directory -Path $tmp | Out-Null
    $zip = Join-Path $tmp "repo.zip"
    Invoke-WebRequest "$url/archive/refs/heads/main.zip" -OutFile $zip
    Expand-Archive $zip -DestinationPath $tmp
    New-Item -ItemType Directory -Force -Path $dir | Out-Null
    Copy-Item (Join-Path $tmp "kanata-dotfiles-main\*") $dir -Recurse -Force
    Remove-Item $tmp -Recurse -Force
}
powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $dir "kanata.ps1") install
Write-Host ""
Write-Host "Fertig. Manuell starten mit:  powershell -ExecutionPolicy Bypass -File $dir\kanata.ps1 start"
