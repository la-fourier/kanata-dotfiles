#!/usr/bin/env bash
# start-einfach.sh – Startet Kanata mit Jhns-Noted Konfiguration
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
CONFIG="$SCRIPT_DIR/../konfig/kanata/profile/jhns-noted.kbd"

# Kanata vorhanden?
if ! command -v kanata >/dev/null 2>&1; then
    echo "❌ Kanata nicht gefunden."
    echo "   Installieren: yay -S kanata"
    echo "   (kein kmonad mehr – diese Config ist für Kanata)"
    exit 1
fi

# Tastatur-Gerät finden
DEVICE=""
for cand in \
    "/dev/input/by-id/usb-Microsoft_Surface_Type_Cover-event-kbd" \
    "/dev/input/by-id/usb-Microsoft_Surface_Type_Cover_2-event-kbd" \
    "/dev/input/by-path/platform-i8042-serio-0-event-kbd"; do
    if [[ -e "$cand" ]]; then DEVICE="$cand"; break; fi
done
if [[ -z "$DEVICE" ]]; then
    for f in /dev/input/by-id/*-event-kbd; do
        [[ -e "$f" ]] && { DEVICE="$f"; break; }
    done
fi
if [[ -z "$DEVICE" ]]; then
    echo "❌ Kein Tastatur-Gerät gefunden."
    echo "   ls /dev/input/by-id/"
    exit 1
fi

# uinput-Berechtigung
if [[ ! -w /dev/uinput ]]; then
    echo "❌ /dev/uinput nicht schreibbar."
    echo "   Dauerhaft: sudo usermod -a -G uinput $USER (dann neu anmelden)"
    echo "   Einmalig:  sudo $0"
    exit 1
fi

echo "✓ Tastatur: $DEVICE"
echo ""
echo "  F6 → Layout wechseln: QWERTZ → Noted → Noted+ → QWERTZ"
echo "  Beenden: Ctrl+C  (oder: lctl+spc+esc gleichzeitig halten)"
echo ""

# Gerätepfad in temporäre Config einsetzen (Kanata nutzt linux-dev in defcfg)
TMPCONF=$(mktemp /tmp/jhns-XXXXXX.kbd)
trap "rm -f $TMPCONF" EXIT
sed "s|linux-dev .*|linux-dev $DEVICE|" "$CONFIG" > "$TMPCONF"

exec kanata --cfg "$TMPCONF"
