# kanata-dotfiles

Eine fertige [Kanata](https://github.com/jtroo/kanata)-Tastaturkonfiguration zum Ausprobieren und Mitnehmen:
das Layout **„Noted⇧“** (Noted-Anordnung, eine Reihe nach oben und eine Spalte nach rechts verschoben) mit
Modifier-Ebenen und Modi für Maus, Fenster und Navigation, damit man die Pfeiltasten nie braucht.
Läuft auf **Linux, macOS und Windows**. Gestartet wird **von Hand**: kein Autostart, kein Dienst, keine Treiber-Installation.

> Gebaut für mein Surface Type Cover mit deutschem Layout. Auf anderen Tastaturen geht es auch,
> aber die Belegung ist auf diese Tastatur zugeschnitten. Lies zuerst [`konfig/kanata/EBENEN.md`](konfig/kanata/EBENEN.md).
> Wer nur testen will, nimmt das Profil `minimal` (Caps Lock = Esc beim Tippen, Strg beim Halten).

## Installation in einem Befehl

**Linux / macOS** (braucht `curl`, `python3`, am besten `git`):

```bash
curl -fsSL https://raw.githubusercontent.com/la-fourier/kanata-dotfiles/main/get.sh | bash
```

**Windows** (PowerShell):

```powershell
irm https://raw.githubusercontent.com/la-fourier/kanata-dotfiles/main/get.ps1 | iex
```

Der Befehl legt das Repo in `~/kanata-dotfiles` ab und besorgt Kanata (unter Linux wird ein schon installiertes
`kanata` genutzt, sonst wird das offizielle Release geladen). Ein zweiter Aufruf aktualisiert alles.
Wer nicht blind `curl | bash` ausführen will: [`get.sh`](get.sh) und [`get.ps1`](get.ps1) sind kurz und lesbar.

## Starten

```bash
~/kanata-dotfiles/kanata start minimal   # erst das einfache Profil testen
~/kanata-dotfiles/kanata start           # volle Konfiguration (jhns-noted)
```

Windows: `powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\kanata-dotfiles\kanata.ps1" start minimal`

- Beenden: `Strg+C` im Terminal.
- **Notausstieg**: linke Strg + Leertaste + Esc gleichzeitig.
- Nur die Config prüfen, ohne zu starten: `kanata start --check`.
- Anderes Standardprofil: Profilname in `~/.config/kanata-dotfiles/profil` schreiben (Windows: `%APPDATA%\kanata-dotfiles\profil`).
- Eigenes Layout: Profil nach `konfig/kanata/profile/<name>.kbd` kopieren und mit `kanata start <name>` starten.

## Was du je nach System noch brauchst

| System | Zusätzlich nötig |
|---|---|
| **Linux** | Zugriff auf `/dev/uinput` und `/dev/input` (Gruppen/udev nach der [Kanata-Anleitung](https://github.com/jtroo/kanata/blob/main/docs/setup-linux.md)); sonst fragt der Wrapper per `sudo`. |
| **macOS** | Karabiner-VirtualHIDDevice-Treiber und Eingabe-Berechtigungen ([Anleitung](https://github.com/jtroo/kanata/blob/main/docs/macos-setup.md)). Das Skript installiert beides nicht. |
| **Windows** | Nichts, es wird die normale `winIOv2`-Variante genutzt. |

**Teststand:** auf Linux geprüft. macOS und Windows sind noch **ungetestet**. Probleme bitte als Issue melden.

---

# Ausführliche Doku

## Befehle

| Befehl | Wirkung |
|---|---|
| `install [--download]` | Kanata bereitstellen. Linux: nutzt `kanata` aus dem PATH (z. B. `/usr/bin/kanata`); `--download` erzwingt das GitHub-Release. macOS/Windows: Download. |
| `update` | `git pull --ff-only` (ohne Remote/Repo: Hinweis, kein Absturz), danach Neuinstallation der Release-Binärdatei. Ein systemweit installiertes Kanata (Paketmanager) wird nicht angefasst. |
| `start [profil]` | Arbeitskopie der Config erzeugen, `kanata --check` ausführen (bei Fehler Abbruch), dann Kanata im Vordergrund starten. |
| `start --check [profil]` | Nur prüfen. |
| `list` | Profile, Standardprofil und `kanata --list` (Geräteliste; unter Windows meist nicht verfügbar). |
| `path` | Zeigt Repo, Profile, Standardprofil und welche Binärdatei verwendet wird. |

Profilnamen: nur `[A-Za-z0-9_-]+`; Datei `konfig/kanata/profile/<name>.kbd`.

**Standardprofil pro Rechner** (nicht im Repo), Reihenfolge: Argument, `KANATA_PROFILE`, Datei
`~/.config/kanata-dotfiles/profil` (Windows: `%APPDATA%\kanata-dotfiles\profil`, eine Zeile mit dem Namen), sonst `jhns-noted`.

Umgebungsvariablen: `KANATA_VERSION=v1.12.0` (Release pinnen), `KANATA_VARIANT=cmd_allowed`, `KANATA_BIN`
(eigene Binärdatei), `KANATA_PORT` (TCP-Port, nur auf Wunsch), `KANATA_LINUX_DEV` (Linux: anderes Eingabegerät).

## Profile

* `jhns-noted`: die echte Konfiguration (QWERTZ / QWERTY / Noted / Noted⇧, Hilfsebenen, Maus-/Fenster-/Navigationsmodi).
  Übersicht mit allen Ebenen: [konfig/kanata/EBENEN.md](konfig/kanata/EBENEN.md).
* `minimal`: Feststelltaste = Esc (tippen) / Strg (halten), sonst nichts. Ausweichlösung für macOS/Windows
  und zum Ausprobieren (Notfallprofil).

Die Geräteauswahl ist **nicht automatisch**: Profil und (unter Linux) Eingabegerät wählst du selbst.

### Was ist in `jhns-noted` Linux-/rechnerspezifisch?

Geprüft am Stand dieser Kopie (der Inhalt der `.kbd` wurde nicht verändert):

* `linux-dev /dev/input/by-id/usb-Microsoft_Surface_Type_Cover-event-kbd` in `defcfg`: fest verdrahtetes Gerät.
  Der Wrapper schreibt eine **temporäre Arbeitskopie**: Existiert das Gerät (Linux), bleibt die Zeile; sonst (anderer Rechner,
  macOS, Windows) wird sie entfernt und Kanata nimmt alle Tastaturen (Linux: mit Warnung). Gezielt: `KANATA_LINUX_DEV=… ./kanata start`.
* `linux-unicode-termination space`: Linux-Option, nur dort wirksam. Unicode-Eingabe (`unicode …`, Griechisch, Mathe-Symbole)
  nutzt unter Linux Strg+Shift+U; macOS/Windows verwenden einen anderen Mechanismus – **dort ungetestet**.
* Tastenkürzel wie `M-pgdn`, `M-y`, `M-spc`, `RA-…` sind auf Sway/Scroll zugeschnitten (Super+…); unter Windows/macOS
  lösen sie Win-/Cmd-Kürzel aus und sind nicht sinnvoll belegt.
* Die Config sendet Tastencodes für ein **deutsches System-Layout** (z. B. `y`/`z` vertauscht). Das Betriebssystem muss auf „Deutsch“ stehen.
* Kommentare verweisen auf `~/.config/sway/…`-Skripte (`layout-sync.py`, Waybar): gehören nicht zu diesem Repo. Der
  Ebenenwechsel läuft ohne sie weiter, nur die Kopplung ans Sway-Layout (xkb) fehlt.
* **Keine** `cmd`-Aktionen, **kein** TCP-Port in der Config, **keine** `/home/…`-Pfade im Code: die normale Binärdatei
  (ohne `cmd_allowed`) genügt. (Nur im Kommentar Zeile 10 steht `~/.config/kanata/EBENEN.md`.)

**Ein Profil für alle Systeme:** `jhns-noted` ist auf Linux, macOS und Windows das Standardprofil (dieselbe `.kbd`).
Der Wrapper erzeugt bei jedem `start`/`start --check` eine temporäre Kopie. Auf macOS/Windows entfernt er darin die
einzeiligen Linux-only-Optionen (`linux-dev`, `linux-unicode-termination`; allgemein `linux-…`-Zeilen ohne Klammer).
Ob Kanata sie dort ohnehin ignorieren würde, steht nicht in der Doku; das Entfernen ist daher die sichere Variante.
Die Sway-Kürzel (`M-pgdn`, `M-y`, `M-spc` …) bleiben unverändert drin und sind dort nur wirkungslos bzw. lösen
Win-/Cmd-Kürzel aus. `minimal` bleibt als Notfallprofil (`./kanata start minimal`).
Nur auf Linux getestet; die Strip-Logik wurde mit `KANATA_OS_TEST=Darwin ./kanata start --check` simuliert
(nur diese Testvariable, nicht für den Alltag). macOS/Windows selbst: ungetestet.

## Welche Kanata-Binärdatei wird geladen?

Abgefragt an `api.github.com/repos/jtroo/kanata/releases/latest` (Stand: v1.12.0). Assets:
`linux-binaries-x64.zip`, `macos-binaries-{x64,arm64}.zip`, `windows-binaries-{x64,arm64}.zip`, `sha256sums`.

| System | Gewählte Datei im ZIP | Begründung |
|---|---|---|
| Linux x64 | `kanata_linux_x64` | Config nutzt kein `cmd` → keine `cmd_allowed`-Variante nötig. Für Linux arm64 gibt es kein Release-Archiv → Paketmanager/`cargo install kanata`. |
| macOS x64/arm64 | `kanata_macos_<arch>` | ebenso |
| Windows | `kanata_windows_tty_winIOv2_<arch>.exe` | winIOv2 braucht keinen Treiber; **wintercept (Interception) wird bewusst nicht verwendet**. `-Variante gui` wählt die GUI-Variante. |

`KANATA_VARIANT=cmd_allowed` wählt jeweils die Variante mit erlaubten `cmd`-Aktionen. Prüfsumme: aus `sha256sums` des
Release (schützt vor kaputtem Download, nicht vor einem kompromittierten Release; fehlt die Datei, gibt es eine Warnung).
Das ZIP wird in einem temporären Ordner geladen; nur die gewählte Datei wird gelesen (kein Entpacken beliebiger Pfade).
Installationsort: `~/.local/share/kanata-dotfiles/bin/kanata` (Windows: `%LOCALAPPDATA%\kanata-dotfiles\bin\kanata.exe`).
Kein Autostart, kein Dienst.

## Ein-Befehl-Installation

Linux/macOS:
```
curl -fsSL https://raw.githubusercontent.com/la-fourier/kanata-dotfiles/main/get.sh | bash
```
Windows (PowerShell):
```
irm https://raw.githubusercontent.com/la-fourier/kanata-dotfiles/main/get.ps1 | iex
```
Das klont das Repo nach `~/kanata-dotfiles` (Windows: `%USERPROFILE%\kanata-dotfiles`, Ziel per `KANATA_DOTFILES_DIR`), fällt ohne git auf ein Archiv-Download zurück und führt `install` aus. Gestartet wird nicht automatisch. Wer vor dem Ausführen lesen will: `get.sh`/`get.ps1` sind kurz.

## Plattformhinweise

**Linux** (Arch/CachyOS: `sudo pacman -S kanata`, Download nur als Ausweichlösung)
* Kanata braucht Zugriff auf `/dev/uinput` (schreiben) und `/dev/input/event*` (lesen). Ist beides vorhanden, startet
  `./kanata start` ohne sudo, sonst mit `sudo`.
* Dauerhaft ohne sudo: Benutzer in die Gruppen `input` und `uinput` (ggf. udev-Regel für `/dev/uinput`), neu anmelden –
  siehe [Kanata-Doku zu Linux](https://github.com/jtroo/kanata/blob/main/docs/platform-known-issues.adoc). Das macht das Repo nicht für dich.

**macOS**
* Benötigt den [Karabiner-VirtualHIDDevice](https://github.com/pqrs-org/Karabiner-DriverKit-VirtualHIDDevice)-Treiber
  (installieren und in den Systemeinstellungen freigeben) und „Eingabeüberwachung“ für das Terminal. Start mit `sudo` (macht `./kanata start` selbst).
* **Ungetestet.**

**Windows**
* winIOv2 braucht keinen Treiber und keine Adminrechte. Ggf. Skriptausführung erlauben:
  `powershell -ExecutionPolicy Bypass -File .\kanata.ps1 start minimal`.
* **Ungetestet** (kein Windows/`pwsh` zur Verfügung beim Erstellen).

## Nächste Ausbaustufe: Geräte filtern

Kanata kennt dafür `defcfg`-Optionen (siehe [config.adoc](https://github.com/jtroo/kanata/blob/main/docs/config.adoc)):
Linux `linux-dev` bzw. `linux-dev-names-include` / `linux-dev-names-exclude`, macOS `macos-dev-names-include`,
Windows nur mit Interception `windows-only-windows-interception-keyboard-hwids`. Noch nicht eingebaut; heute reichen
`KANATA_LINUX_DEV` und die Profilwahl.

## Linux-Extras (optional, `linux/`)

Nicht Teil des generischen Wegs, nur Beispiele aus meinem Sway-Setup (nicht pflichtig):

* `linux/start-sway.sh`: Dauerschleife mit Wächter (Neustart bei Absturz/Neuanmeldung des Type Covers), erzeugt vorher die
  Hilfsebenen, stellt per `swaymsg` xkb um. Sie ist an Surface + Sway gebunden und wird aus der Sway-Config gestartet.
* `linux/test-sway.sh`: startet diese Schleife neu (`pkill -x kanata`).
* `linux/start-einfach.sh`: älteres Einfach-Startskript mit Gerätesuche.

## Entwickeln / Tests

* `python3 -I konfig/kanata/generiere-ebenen.py` erzeugt die Hilfsebenen im Profil `jhns-noted.kbd` neu (schreibt in die Datei!).
  Nach Änderungen an Ebenen ausführen. `KBD_CFG=…` leitet auf eine andere Datei um.
* `python3 -I konfig/kanata/tests/statisch.py`: statische Prüfung, startet kein Kanata.
* `python3 -I konfig/kanata/tests/e2e.py`: End-to-End-Test mit virtueller Tastatur (uinput, Wayland-Hilfen, ca. 3 min; nur Linux, startet eine zweite Kanata-Instanz).
  `tests/vkbd.py` ist ein Hilfsprogramm dazu.
* Struktur: Wrapper im Wurzelverzeichnis, Inhalte unter `konfig/<programm>/` – weitere Programme lassen sich später daneben legen.
  (Der Ordner heißt nicht `kanata/`, weil dort schon der Wrapper `kanata` liegt.)

Eine Lizenzdatei fehlt absichtlich (Rechteinhaber/Lizenz nicht festgelegt).
