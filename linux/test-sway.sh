#!/usr/bin/env bash
# Kanata läuft in Sway/Scroll jetzt automatisch (start-sway.sh).
# Dieses Skript startet es nur neu – genau wie Super+Shift+K.
if pgrep -f 'kanata/start-sway.sh' >/dev/null; then
    pkill -x kanata && echo "✓ Kanata wird neu gestartet (Hilfsebenen werden neu erzeugt)."
else
    echo "Autostart läuft nicht (nicht in Sway/Scroll?) – starte ihn jetzt im Hintergrund."
    setsid -f "$(cd -- "$(dirname -- "$(readlink -f -- "${BASH_SOURCE[0]}")")" && pwd)/start-sway.sh" >/dev/null 2>&1
fi
echo "Log: tail -f ~/.cache/kanata.log"
