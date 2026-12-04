#!/usr/bin/env bash
# Ein-Befehl-Installation (Linux/macOS):
#   curl -fsSL https://raw.githubusercontent.com/la-fourier/kanata-dotfiles/main/get.sh | bash
# Holt das Repo nach ~/kanata-dotfiles (KANATA_DOTFILES_DIR ändert das Ziel) und führt ./kanata install aus.
# Gestartet wird NICHT automatisch: danach  ~/kanata-dotfiles/kanata start
set -euo pipefail
URL="https://github.com/la-fourier/kanata-dotfiles"
DIR="${KANATA_DOTFILES_DIR:-$HOME/kanata-dotfiles}"

if [ -d "$DIR/.git" ]; then
    echo "• Repo vorhanden, aktualisiere: $DIR" >&2
    git -C "$DIR" pull --ff-only || echo "• git pull fehlgeschlagen, nutze vorhandenen Stand." >&2
elif [ -e "$DIR" ] && [ -n "$(ls -A "$DIR" 2>/dev/null)" ]; then
    echo "Fehler: $DIR existiert und ist kein Git-Repo." >&2; exit 1
elif command -v git >/dev/null 2>&1; then
    git clone --depth 1 "$URL.git" "$DIR"
else
    command -v curl >/dev/null 2>&1 && command -v tar >/dev/null 2>&1 || { echo "Fehler: git oder (curl und tar) nötig." >&2; exit 1; }
    mkdir -p "$DIR"
    curl -fsSL "$URL/archive/refs/heads/main.tar.gz" | tar -xz --strip-components=1 -C "$DIR"
fi
chmod +x "$DIR/kanata"
"$DIR/kanata" install
echo
echo "Fertig. Manuell starten mit:  $DIR/kanata start"
