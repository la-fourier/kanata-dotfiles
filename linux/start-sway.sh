#!/usr/bin/env bash
# Kanata dauerhaft in Sway/Scroll – wird von ~/.config/sway/common.conf gestartet.
#   • erzeugt vor jedem Start die Hilfsebenen neu (generiere-ebenen.py)
#   • startet Kanata nach Absturz, Notausstieg oder Abziehen des Type Covers neu
#   • läuft Kanata nicht, gilt xkb de / us / Noted (Alt+Shift oder Super+Strg+Leertaste wechselt)
# Neu starten (z. B. nach Config-Änderung): Super+Shift+K  (= pkill -x kanata)
# Log: ~/.cache/kanata.log

exec 9>"${XDG_RUNTIME_DIR:-/tmp}/kanata-autostart.lock"
flock -n 9 || exit 0                       # nur eine Schleife gleichzeitig

REPO="$(cd -- "$(dirname -- "$(readlink -f -- "${BASH_SOURCE[0]}")")/.." && pwd)"   # Repo-Wurzel (kanata-dotfiles)
CFG="$REPO/konfig/kanata/profile/jhns-noted.kbd"
LOG="$HOME/.cache/kanata.log"
TMPCONF="${XDG_RUNTIME_DIR:-/tmp}/jhns-noted-aktiv.kbd"
mkdir -p "$(dirname "$LOG")"
# Log klein halten: ab 2 MB wird es zu kanata.log.alt (nur eine alte Generation)
[[ $(stat -c%s "$LOG" 2>/dev/null || echo 0) -gt 2000000 ]] && mv -f "$LOG" "$LOG.alt"

xkb_kanata()   { swaymsg 'input type:keyboard xkb_layout de' >/dev/null
                 swaymsg 'input type:keyboard xkb_variant ""' >/dev/null
                 swaymsg 'input type:keyboard xkb_options ""' >/dev/null; }
xkb_ohne()     { swaymsg 'input type:keyboard xkb_layout de,us,de' >/dev/null
                 swaymsg 'input type:keyboard xkb_variant ,,noted' >/dev/null
                 swaymsg 'input type:keyboard xkb_options grp:alt_shift_toggle' >/dev/null; }

find_device() {
    for cand in /dev/input/by-id/usb-Microsoft_Surface_Type_Cover*-event-kbd \
                /dev/input/by-path/platform-i8042-serio-0-event-kbd; do
        [[ -e "$cand" ]] && { echo "$cand"; return; }
    done
}

while true; do
    DEVICE=$(find_device)
    if [[ -z "$DEVICE" || ! -w /dev/uinput ]] || ! command -v kanata >/dev/null; then
        xkb_ohne; sleep 5; continue            # kein Type Cover → normales Noted, später erneut
    fi
    /usr/bin/python3 -I "$REPO/konfig/kanata/generiere-ebenen.py" >>"$LOG" 2>&1
    sed "s|linux-dev .*|linux-dev $DEVICE|" "$CFG" > "$TMPCONF"
    xkb_kanata
    echo "$(date '+%F %T') Start mit $DEVICE" >>"$LOG"
    kanata --cfg "$TMPCONF" --port 5829 >>"$LOG" 2>&1 &
    KPID=$!
    # Wächter: meldet sich das Type Cover neu an (Dock, Abziehen, Suspend), verliert
    # Kanata das Gerät, läuft aber weiter → Tasten kämen roh als QWERTZ. Dann neu starten.
    ZIEL=$(readlink -f "$DEVICE"); sleep 3
    while kill -0 "$KPID" 2>/dev/null; do
        if [[ "$(readlink -f "$DEVICE" 2>/dev/null)" != "$ZIEL" ]] \
           || ! ls -l "/proc/$KPID/fd" 2>/dev/null | grep -q -- "-> $ZIEL\$"; then
            echo "$(date '+%F %T') Gerät verloren/neu → Neustart" >>"$LOG"
            kill "$KPID" 2>/dev/null; break
        fi
        sleep 3
    done
    wait "$KPID"
    echo "$(date '+%F %T') Kanata beendet (Code $?)" >>"$LOG"
    xkb_ohne
    sleep 2
done
