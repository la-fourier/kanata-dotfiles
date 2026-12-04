# Kanata-Ebenen – Noted⇧ (dein Hauptlayout)

Die Tasten sind nach der **QWERTZ-Beschriftung** auf dem Type Cover angeordnet.
`·` = nichts (gesperrt), leer = wie in der Grundebene.

**Ebenen-Tasten:** **antippen** gilt für die nächste Taste (One-Shot, 2 s).
**Halten** gilt, solange du hältst. Zum Navigieren und für mehrere Ziffern also halten.

## Feste Modi – ohne Halten, ohne Pfeiltasten (Super oder Strg mehrfach antippen)

Die Modi funktionieren in **allen Layouts** (QWERTZ, Noted, Noted⇧). Die physischen Pfeiltasten brauchst du nie.

| Taste | Wirkung |
|---|---|
| Super halten | normales Super, z. B. Super+⏎ |
| Super 2× | **MAUS-Modus**: Zeiger, Klicks, Mausrad |
| Super 3× | **FENSTER-Modus**: Fenster, Workspaces, Tabs, also alles, was die Gesten können |
| Super 4× | **NAV-Modus**: Text und Cursor |
| Strg 2× (links unten oder Daumen B) | **F-TASTEN-Modus**: F1–F12 |
| Strg halten / B antippen | normales Strg / Strg für die nächste Taste |

**Zurück zum Tippen:** dieselbe Folge noch einmal (z. B. nochmal 2× Super), **oder Esc-Taste, oder 1**. Ein anderer Modus lässt sich direkt anwählen, der vorige geht dabei aus.

Welcher Modus aktiv ist, zeigt Waybar an: gelb = MAUS, blau = FENSTER, grün = NAV, lila = F-TASTEN.
Alle drei Modi nutzen **dasselbe Kreuz** (9 = ↑, I O P = ← ↓ →); nur die Bedeutung wechselt.
Die Daumen (Shift, Strg, Alt, Super, Leertaste) funktionieren normal weiter.

**Regel in jedem Modus:** Kreuz = hingehen · **+ Shift** = mitnehmen · **+ Strg** = größer/weiter · **+ Alt** = Verlauf/Ansicht

### NAV-Modus (4× Super)

```
Taste:  3    4      5      6    7    8    9  0    ß
        Esc  Suchen Zurück Vor  Bld↑ Pos1 ↑  Ende Entf
Taste:   E    R     T     Z      U    I  O  P  Ü
         Alt  Shift Strg  Super  Bld↓ ←  ↓  →  ⌫
Taste:   D     F      G      H       J       K     L  Ö     Ä
         Rückg Ausschn Kopier Einfüg Wiederh Wort← ·  Wort→ Wort⌫
```

Zum Markieren R halten und dabei das Kreuz benutzen.

### FENSTER-Modus (3× Super) – alle Gesten- und Mausfunktionen per Taste

```
Taste:  2      3       4        5        6         7         8      9    0       ß          ´        ⌫
        schl.  Starter Terminal Vollbild schwebend Übersicht erstes Fok↑ letztes schweb↔kach neuerTab Tab zu
Taste:   W   E   R   T   Z   U      I     O     P     Ü
         WS1 WS2 WS3 WS4 WS5 Tab←   Fok←  Fok↓  Fok→  breiter
Taste:   S   D   F   G   H    J     K      L       Ö      Ä
         WS6 WS7 WS8 WS9 WS10 Tab→  WS←    Scratch WS→    schmaler
```

| mit Daumen | Wirkung |
|---|---|
| **Shift** + Kreuz | Fenster verschieben |
| **Shift** + WS-Taste / K / Ö | Fenster auf diesen / den vorigen / den nächsten Workspace mitnehmen |
| **Shift** + L | Fenster in den Scratchpad legen |
| **Shift** + Ü / Ä | höher / niedriger |
| **Shift** + 7 | Übersicht aller Workspaces (Scroll) |
| **Strg** + Kreuz | Größe ändern: I schmaler, P breiter, 9 niedriger, O höher |
| **Alt** + Ü / Ä | hinein-/herauszoomen (Scroll) |

Welche Taste welche Geste ersetzt:

| Geste | Taste |
|---|---|
| 3 Finger wischen | Kreuz |
| 3 Finger auseinander/zusammen | Ü / Ä |
| 4 Finger ← / → | Ö / K |
| 4 Finger ↑ | 7 |
| 4 Finger ↓ | L |
| 4 Finger auseinander/zusammen | 5 / 6 |
| Super + Rad | K / Ö |
| Super + Mitteltaste | 6 |
| Super + Maus ziehen | Shift + Kreuz bzw. Strg + Kreuz |

### MAUS-Modus (2× Super) – Maus und alle Gesten

```
Taste:  3    4         5        6      7     8     9       0     ß         ´
        Esc  Übersicht M-zurück M-vor  Rad↑  WS←   Zeiger↑ WS→   Vollbild  schwebend
Taste:   W        E       R      T      Z       U      I       O       P       Ü
         langsam  Rechts  Mitte  Links  schnell Rad↓   Zeiger← Zeiger↓ Zeiger→ breiter
Taste:   S          D          F        G       H       J        K     L        Ö     Ä
         Fenster    Fenster-   Ziehen   Doppel- Dreifach Zeiger  Rad←  Scratch- Rad→  schmaler
         verschieb. größe      an/aus   klick   klick   springen       pad
```

Die Klicks liegen wie auf einer Maus: Zeigefinger (T) = links. Gesten-Tasten wie im FENSTER-Modus, wo frei.
- **Ziehen:** T halten und das Kreuz benutzen – oder **F** einmal tippen (linke Taste bleibt gedrückt), Kreuz, **F** nochmal.
- **Fenster verschieben / Größe ändern** (wie Super + Maus ziehen): **S** bzw. **D** tippen, Kreuz, nochmal tippen.
- **Doppel-/Dreifachklick:** G / H (Wort / Absatz markieren).
- **Maus-Seitentasten:** 5 / 6 = zurück / vor (Browser, Dolphin).
- **Zeiger springen (J):** Der Bildschirm ist eine *unsichtbare Tastatur* – die drei Buchstabenreihen des aktiven Layouts liegen über dem Bildschirm (obere Reihe = oberes Drittel; jede Taste an ihrer echten waagrechten Position samt Reihenversatz, die äußeren Tasten reichen bis zum Rand). 1. Taste = grobes Feld dort, wo die Taste auf der Tastatur liegt (nur feines Gitter sichtbar). 2. Taste = feines Feld darin (jetzt kleine Buchstaben eingeblendet), Leertaste = Mitte des groben Felds, Esc = abbrechen. Danach wieder MAUS-Modus. J nochmal während es läuft = abbrechen. Nach 12 s ohne Taste bricht es von selbst ab.
- **Festhalter (S/D/F)** werden bei jedem Modus-Wechsel (Super 2×/3×/4×, Strg 2×, Esc, 1) automatisch gelöst – vorher blieb nach 2× Super Super bzw. die linke Maustaste hängen. Skript: `~/.config/sway/scripts/bildschirm/zeiger-springen.py` (nutzt `wl-kbptr`).
- **Genau oder schnell:** W bzw. Z gedrückt halten.
- Beim Verlassen (Esc, 1) werden festgehaltene Tasten (F, S, D) automatisch losgelassen.

### F-TASTEN-Modus (2× Strg)

```
Taste:  2  3  4  5  6  7  8  9  0  ß   ´   ⌫
        F1 F2 F3 F4 F5 F6 F7 F8 F9 F10 F11 F12      (wie A halten)
Taste:   E   R     T    Z            I  O  P
         Alt Shift Strg Super        F4 F5 F6
Taste:                               K  L  Ö
                                     F1 F2 F3        Leertaste (N) = F10
```

Rechts liegt derselbe Block wie der Ziffernblock auf Ebene 4: Ziffer n = Fn. Die linke Hand hält dazu Alt/Shift/Strg, z. B. E + I = Alt+F4.

## Shift, Ebene 3 und Ebene 4 mehrfach tippen

Gilt für **Shift**, **Mod3** und **Mod4** in allen Layouts.

| Aktion | Wirkung |
|---|---|
| halten | wie gewohnt |
| 1× tippen | gilt für das nächste Zeichen |
| **2× tippen** | gilt für die nächsten **zwei** Zeichen (Esc bricht ab) |
| **3× tippen** | **feststellen**; nochmal 3× löst |
| **beide Tasten derselben Art zusammen** | **feststellen**; nochmal beide löst |

Welche Tasten zusammengehören:

| | Noted⇧ | Noted |
|---|---|---|
| Shift | ⇧ links + Daumen M | ⇧ links + ⇧ rechts |
| Mod3 (Ebene 3) | Caps + „,“ | Caps + Ä |
| Mod4 (Ebene 4) | „.“ + AltGr | < + AltGr |

- **Shift feststellen** ist Caps Lock und wirkt nur auf Buchstaben.
- **Waybar zeigt an, was festgestellt ist:** „⇪ FEST“ für Caps Lock, „⌨ Ebene 3“ bzw. „⌨ Ebene 4“ für die Ebenen.
- **Geändert:** AltGr ist in Noted⇧ jetzt **Mod4** (vorher Mod3), wie bei Neo. Mod3 erreichst du über Caps und „,“.

## Config neu laden

Nach einer Änderung an `jhns-noted.kbd`: **Super+Shift+K**. Kanata startet neu, erzeugt die Hilfsebenen neu und steht danach auf QWERTZ; mit F7 wechselst du zurück.
(A halten + Esc lädt nur die Datei neu, ohne die Hilfsebenen.)

## Ebene 1 – Buchstaben

```
Taste:  ^   1   2   3   4   5   6   7   8   9   0   ß   ´   ⌫
        –   Esc z   y   u   a   q   p   b   m   l   f   j   ß
Taste:  Tab  Q   W   E   R   T   Z   U   I   O   P   Ü   +
        –   Tab  c   s   i   e   o   d   t   n   r   h   ⌫
Taste:  ⇪    A   S   D   F   G   H   J   K   L   Ö   Ä   #   ⏎
        Eb3  Fn  v   x   ü   ä   ö   w   g   ,   .   k   ⏎   –
Taste:  ⇧  <    Y    X   C   V     B    N   M   ,   .   /    ⇧
        ⇧  Fen  Nav  –   Alt Super Strg ␣   ⇧   Eb3 Eb4 Gr   Maus
(Daumencluster Noted⇧: C Alt, V Super, B Strg, N Leertaste, M Shift, Komma Mod3, Punkt Mod4, / Griechisch, rechtes Shift-Feld Maus; X gesperrt.)
(< und Y halten = kurze Ebenen; bequemer sind die festen Modi oben. AltGr rechts = Eb4)
```

**– = stumm:** ^, Tab und Enter tun in Noted⇧ nichts – Esc, Tab und Enter liegen nur auf den verschobenen Tasten 1, Q und # (also z. B. Terminal = Super+#).

Die F-Reihe bleibt normal. **F7** wechselt das Layout, F12 ist ⌫, Entf ist ⏎.


## Ebene 3 – Sonderzeichen („,“ oder Caps: tippen, halten, 2×, 3×)

```
Taste:  2   3   4   5   6   7   8   9   0   ß   ´   ⌫
        …   _   [   ]   ^   !   <   >   =   &   @   ſ
Taste:   W   E   R   T   Z   U   I   O   P   Ü
         \   /   {   }   *   ?   (   )   -   :
Taste:   S   D   F   G   H   J   K   L   Ö   Ä
         #   $   |   ~   `   +   %   "   '   ;
```

Hältst du zusätzlich Shift (links oder Daumen M), bekommst du **Ebene 5, Griechisch**. Hältst du stattdessen Mod4 (bzw. Mod3, wenn du mit Mod4 anfängst), bekommst du **Ebene 6, Mathematik**.

## Ebene 4 – Navigation + Ziffernblock („.“ oder AltGr: tippen, halten, 2×, 3×)

```
Taste:  F9  F10 F11 F12
        Tab  /   *   -
Taste:  2    3   4   5    6     7   8   9   0   ß   ´   ⌫
        Bld↑ ⌫   ↑   Entf Bld↓  ·   7   8   9   +   -   ;
Taste:   W    E   R   T    Z    U   I   O   P   Ü
         Pos1 ←   ↓   →    Ende ·   4   5   6   .
Taste:   S    D   F   G    H     J   K   L   Ö   Ä
         Esc  Tab Einf ⏎   Rückg :   1   2   3   ,
                         Leertaste (N) = 0
```

Die Ziffern stehen senkrecht übereinander wie auf einem echten Ziffernblock.

## Ebene 6 – Mathematik (Mod3 + Mod4 zusammen, Noted⇧ und Noted)

Noted⇧ (Zahlenreihe bis untere Reihe, Tasten wie bei Ebene 1):

```
Taste:  2  3  4  5  6  7  8  9  0  ß  ´  ⌫
        ℤ  ℵ  ×  ∀  ℚ  Π  ∂  ↦  Λ  Φ  Θ  ∘
Taste:   W  E  R  T  Z  U  I  O  P  Ü
         ℂ  Σ  ∫  ∃  ∈  Δ  ∇  ℕ  ℝ  Ψ
Taste:   S  D  F  G  H  J  K  L  Ö  Ä
         √  Ξ  ∪  ∩  ⊂  Ω  Γ  ⇐  ⇔  ⇒
```

Erreichen: Mod3 halten und Mod4 dazu (oder umgekehrt), oder Mod3/Mod4 antippen (One-Shot). Belegung nach xkeyboard-config de(noted), Ebene 7; unbelegte Tasten sind gesperrt. Über Unicode-Eingabe (nur GTK-Apps), außer × und Ω, die unter `de` als AltGr-Kombination getippt werden.

## Griechisch („/“ antippen/halten)

```
Taste:  2  3  4  5  6  7  8  9  0  ß  ´  ⌫
        ζ  υ  ·  α  ϕ  π  β  μ  λ  φ  θ  ς
Taste:   W  E  R  T  Z  U  I  O  P  Ü
         χ  σ  ι  ε  ο  δ  τ  ν  ρ  ψ
Taste:   S  D  F  G  H  J  K  L  Ö  Ä
         ·  ξ  ·  η  ϵ  ω  γ  ϱ  ϑ  κ
```

Das läuft über Unicode-Eingabe und funktioniert nur in GTK-Apps (Firefox, Dateidialoge …). In anderen Apps erscheint stattdessen z. B. `u3c0`; es wird aber nie ungewollt Enter gesendet. Dasselbe gilt für … und ſ auf Ebene 3.

## Text-Navigation (Y halten)

```
Taste:  3    4      5      6    7    8    9  0    ß
        Esc  Suchen Zurück Vor  Bld↑ Pos1 ↑  Ende Entf
Taste:   E    R     T     Z      U    I  O  P  Ü
         Alt  Shift Strg  Super  Bld↓ ←  ↓  →  ⌫
Taste:   D     F      G      H       J       K     L  Ö     Ä
         Rückg Ausschn Kopier Einfüg Wiederh Wort← ·  Wort→ Wort⌫
```

Die linke Hand hält die Modifier, die rechte bewegt den Cursor. Beispiel: Y + R + I markiert Zeichen für Zeichen nach links.

## Fenster – Sway/Scroll (< halten)

```
Taste:  2      3       4        5        6        7         8      9     0      ß
        schl.  Starter Terminal Vollbild schwebend Übersicht erstes Fok↑ letztes Fenster↑
Taste:   W   E   R   T   Z   U   I     O     P     Ü
         WS1 WS2 WS3 WS4 WS5 ·   Fok←  Fok↓  Fok→  breiter
Taste:   S   D   F   G   H   J   K     L     Ö     Ä
         WS6 WS7 WS8 WS9 WS10 ·  Fen←  Fen↓  Fen→  schmaler
```

Mit Shift dazu wird das Fenster auf den Workspace verschoben (WS = Workspace). „Breiter“ und „schmaler“ gelten nur in Scroll.

## Maus (rechtes Shift-Feld halten)

```
Taste:  4        9
        Maus↑    Rad↑
Taste:   E      R      T      I      O      P
         Maus←  Maus↓  Maus→  Klick  Mitte  Rechts
Taste:                               L
                                     Rad↓
```

## F-Tasten (A halten)

Die Tasten 2 bis ⌫ geben F1 bis F12.

---

# Noted (normal, ohne Verschiebung)

Die Belegung entspricht exakt dem offiziellen Noted:

| Taste | Funktion |
|---|---|
| Caps, Ä | Mod3 (Ebene 3) |
| <, AltGr | Mod4 (Ebene 4) |
| # halten | Text-Navigation (antippen gibt ´) |
| Shift in Ebene 3 | Griechisch |

Die Ebenen liegen an denselben Buchstaben wie oben, nur nicht verschoben.


---

# Gesperrte Tasten und Notausstieg

- **Unbelegt = gesperrt.** `block-unmapped-keys yes` sperrt jede Taste, die nicht in `defsrc` steht. Positionen ohne Funktion sind `XX` (nichts passiert), nicht `_`.
- **`_` (Durchreichen) gibt es nur noch bewusst:** F-Reihe, Modifier, Esc/Tab/⌫/⏎/Leertaste/Pfeile und in den Noted⇧-Unterebenen der Daumencluster samt freier Spalte (1, Q, A, #, <), damit Shift/Strg/Alt/Super dort weiter wirken. Alle Zeichentasten ohne Belegung sind `XX`.
- **Hardware-Tasten bleiben in jeder Ebene unverändert** (in `defsrc` aufgenommen): Stumm, Leiser, Lauter, Dunkler, Heller, Play, Zurück, Vor, Pos1, Ende, Bild↑, Bild↓, Einfg, Druck.
- Die Hilfsebenen (`*-2a`, `*-2b`, `*-held`) erzeugt `generiere-ebenen.py`; sie übernehmen `XX` aus ihrer Quelle.

## Notausstieg

| Was | Taste |
|---|---|
| kanata beenden | **linkes Strg + Leertaste + Esc** gleichzeitig (physische Tasten, wirkt vor jeder Belegung) |
| Layout wechseln | **F7** (QWERTZ → Noted → Noted⇧ → QWERTZ); **Super+Strg+Leertaste** = voriges Layout, **Super+Strg+Shift+Leertaste** = Auswahl inkl. QWERTY (US) |
| Config neu laden | **Super+Shift+K** (beendet kanata, `start-sway.sh` startet es neu) |

**Achtung:** `start-sway.sh` startet kanata nach dem Notausstieg nach 2 s wieder. Dauerhaft beenden: `pkill -f kanata/start-sway.sh; pkill -x kanata`.

## Prüfen

- `/usr/bin/python3 -I konfig/kanata/tests/statisch.py` (Sekunden, startet kein kanata): Tastenzahl, Sperre, Daumencluster, Shift+Mod3 → Ebene 5, Mod3+Mod4 → Ebene 6, Notausstieg-Tasten, F7-Zyklus.
- `/usr/bin/python3 -I konfig/kanata/tests/e2e.py` (ca. 3 min, virtuelle Tastatur).
