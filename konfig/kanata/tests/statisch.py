#!/usr/bin/python3 -I
"""Statische Prüfung von jhns-noted.kbd (ohne uinput, ohne kanata zu starten).
Aufruf: /usr/bin/python3 -I konfig/kanata/tests/statisch.py [datei.kbd]
Prüft: kanata --check, Tastenzahl je Ebene, Daumencluster Noted⇧ (C = Alt, x gesperrt),
Sperre unbelegter Tasten (block-unmapped-keys, Hardware-Tasten in defsrc, kein `_` auf
Zeichentasten in Unterebenen), Notausstieg- und Ebenenwechsel-Tasten (Esc, Leertaste,
Strg links, F7)."""
import os, re, subprocess, sys
CFG = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'profile', 'jhns-noted.kbd')
text = open(CFG).read()
code = re.sub(r';;[^\n]*', '', text)

def toks(s):
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c.isspace(): i += 1; continue
        if c == '(':
            d, j = 0, i
            while True:
                if s[j] == '(': d += 1
                elif s[j] == ')':
                    d -= 1
                    if d == 0: break
                j += 1
            out.append(s[i:j + 1]); i = j + 1; continue
        j = i
        while j < len(s) and not s[j].isspace() and s[j] not in '()': j += 1
        out.append(s[i:j]); i = j
    return out

layers, defsrc, cfg = {}, None, ''
for f in toks(code):
    t = toks(f[1:-1])
    if t[0] == 'deflayer': layers[t[1]] = t[2:]
    elif t[0] == 'defsrc': defsrc = t[1:]
    elif t[0] == 'defcfg': cfg = f
fails = []
def check(ok, msg):
    print(('ok    ' if ok else 'FEHLER ') + msg)
    if not ok: fails.append(msg)

r = subprocess.run(['kanata', '--check', '--cfg', CFG], capture_output=True, text=True)
check('config file is valid' in r.stdout + r.stderr, 'kanata --check')
check(all(len(l) == len(defsrc) for l in layers.values()), f'jede Ebene hat {len(defsrc)} Einträge ({len(layers)} Ebenen)')
check(re.search(r'block-unmapped-keys\s+yes', cfg) is not None, 'defcfg: block-unmapped-keys yes')
check(re.search(r'process-unmapped-keys\s+no', cfg) is not None, 'defcfg: process-unmapped-keys no')
HW = 'mute vold volu brdn brup pp prev next home end pgup pgdn ins prnt'.split()
check(all(k in defsrc for k in HW), 'Hardware-Tasten (Lautstärke, Helligkeit, Medien, Pos1/Ende …) in defsrc')
for k in ('esc', 'spc', 'lctl', 'f7'):
    check(k in defsrc, f'Notausstieg/Wechsel: {k} in defsrc')
pos = {k: i for i, k in enumerate(defsrc)}
ns = layers['noted-shift']
def at(layer, k): return layers[layer][pos[k]]
# Daumencluster Noted⇧ (physische Taste -> Funktion): C Alt, V Super, B Strg, N Leertaste, M Shift, Komma Mod3, Punkt Mod4, / Griechisch, rechtes Shift-Feld Maus
for k, a, what in (('x', 'XX', 'gesperrt'), ('c', '@t-al', 'Alt'), ('v', '@t-su', 'Super'), ('b', '@t-cd', 'Strg'), ('n', 'spc', 'Leertaste'),
                   ('m', '@sh-s', 'Shift'), (',', '@t3', 'Mod3'), ('.', '@t4', 'Mod4'), ('/', '@t5', 'Griechisch'), ('rsft', '@msh', 'Maus')):
    check(at('noted-shift', k) == a, f'Noted⇧: {k.upper()} = {what}')
thumb = [at('noted-shift', k) for k in ('102d', 'z', 'c', 'v', 'b', 'n', 'm', ',', '.', '/')]
check(not any(re.fullmatch(r'[a-z]', a) for a in thumb), 'Noted⇧: kein Buchstabe im Daumencluster')
check('XX' not in thumb, 'Noted⇧: keine gesperrte Taste im Daumencluster')
# Kombinationen: Shift + Mod3 = Ebene 5, Mod3 + Mod4 = Ebene 6
check('ns-l5' in layers and 'ns-l6' in layers and 'l6' in layers, 'Ebenen 5 und 6 existieren')
check(all(at('ns-l3', k) == '@ns5h' for k in ('lsft', 'm')), 'Mod3 + Shift (links, Daumen M) = Ebene 5')
check(re.search(r'ns5h\s+\(layer-while-held ns-l5\)', code) is not None, 'Alias ns5h = Ebene 5 (Griechisch)')
check(at('noted-shift', ',') == '@t3' and at('ns-l3', '.') == '@t6' and at('ns-l3', 'ralt') == '@t6', 'Mod3 gehalten + Mod4 = Mod6')
check(at('ns-l4', ',') == '@t6' and at('ns-l4', 'caps') == '@t6', 'Mod4 gehalten + Mod3 = Mod6')
check(re.search(r't6\s+\(tap-hold-press \$tt \$tt \(one-shot \$os \(layer-while-held ns-l6\)\) \(layer-while-held ns-l6\)\)', code) is not None, 'Alias t6 = Ebene 6')
check(at('l3', '102d') == '@t6n' and at('l4', 'caps') == '@t6n', 'Noted: Mod3+Mod4 = Mod6 ebenfalls')
check(sum(1 for e in layers['ns-l6'] if e.startswith('(unicode')) >= 30, 'Ebene 6 (Mathematik) belegt')
check(at('fest-fn', 'n') == 'f10', 'F-Tasten-Modus: Leertasten-Daumen N = F10')
check(at('ns-l4', 'n') == '0' and at('ns-l4', 'spc') == '0', 'Mod4 + Leertaste (N und echte) = 0')
check(ns[pos['esc']] == 'esc' and ns[pos['lctl']] == '@ctl' and ns[pos['spc']] == 'spc', 'Noted⇧: Esc, Strg links, Leertaste unverändert')
check(layers['qwertz'][pos['f7']] == '@toN' and layers['noted'][pos['f7']] == '@toS' and ns[pos['f7']] == '@toQ', 'F7-Zyklus qwertz→noted→noted-shift→qwertz')
check(layers['qwerty'][pos['f7']] == '@toQ', 'F7 in QWERTY (US) → zurück zu QWERTZ')
for n in layers:
    if not n.startswith(('qwertz', 'noted')) and n not in ('noted', 'qwerty'):
        check(layers[n][pos['f7']] in ('_', 'f7', 'XX') or not layers[n][pos['f7']].startswith('@to'), f'{n}: F7 ändert Ebene nicht')
STRUCT = set('esc f1 f2 f3 f4 f5 f6 f7 f8 f9 f10 f11 f12 del bspc tab ret lsft rsft lctl rctl lalt ralt lmet spc up left down rght caps'.split())
KEEP_NS = {'grv', '1', 'q', ']', 'a', '\\', '102d', 'z', 'x', 'c', 'v', 'b', 'n', 'm', ',', '.', '/'}
KEEP_N = {"'", '\\', '102d'} | set('qwertyuiopasdfghjkl;[]zxcvbnm,./')   # Noted-Zeichen liegen auf Buchstabentasten; nur Zahlenreihe wird geprüft
HWS = set(HW)
for n, l in layers.items():
    if n in ('qwertz', 'noted', 'noted-shift') or n.startswith(('sh2-', 'shheld-')): continue   # Shift-Hilfsebenen liegen bewusst über der Basis
    keep = KEEP_N if n.startswith(('l3', 'l4', 'l5', 'l6', 'nav')) else KEEP_NS
    bad = [k for k, e in zip(defsrc, l) if e == '_' and k not in STRUCT and k not in keep and k not in HWS]
    check(not bad, f'{n}: keine durchgereichten Zeichentasten {bad if bad else ""}')
check(all(a != '_' for n in ('qwertz', 'noted', 'noted-shift') for a in layers[n]), 'Basisebenen ohne `_`')
sys.exit(1 if fails else 0)
