#!/usr/bin/python3 -I
"""Erzeugt die Hilfsebenen für Mehrfach-Tippen von Shift/Mod3/Mod4 in jhns-noted.kbd.

Warum generiert? Kanata kann „die nächsten ZWEI Zeichen“ nicht direkt. Lösung:
  2× tippen  → One-Shot auf Ebene X-2. Jede Taste dort tippt ihr Zeichen UND
               legt danach noch einmal einen One-Shot für das zweite Zeichen.
  halten     → Ebene X-held = Kopie von X, in der die *andere* Taste derselben Art
               feststellt (beide Shift = Caps Lock, beide Mod3 = Mod3-Lock …).
Die Kopien müssen exakt zu den echten Ebenen passen, deshalb werden sie aus ihnen
erzeugt. Nach jeder Änderung an Ebenen: dieses Skript ausführen (linux/start-sway.sh tut
das beim Start automatisch).
"""
import re, sys, os

CFG = os.environ.get('KBD_CFG') or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'profile', 'jhns-noted.kbd')
START = ';; >>> GENERIERT von generiere-ebenen.py – nicht von Hand ändern'
END = ';; <<< GENERIERT'
ROWS = [14, 14, 13, 14, 13, 6, 3, 14]   # letzte Reihe: Hardware-Tasten (Lautstärke …)

# Mod-Ebenen: Name → (Partner-Slots, die feststellen, Lock-Alias)
MODLAYERS = {
    'l3':    (['caps', "'"],  '@tg-l3n'),   # Noted: Mod3 = Caps, Ä
    'l4':    (['102d', 'ralt'], '@tg-l4n'), # Noted: Mod4 = <, AltGr
    'ns-l3': (['caps', ','],  '@tg-l3s'),   # Noted⇧: Mod3 = Caps, Komma
    'ns-l4': (['.', 'ralt'],  '@tg-l4s'),   # Noted⇧: Mod4 = ".", AltGr
}
SHIFTBASES = ['qwertz', 'noted', 'noted-shift']
# Tasten, die als „Zeichen“ zählen (für Shift-zwei-Zeichen)
TYPING = set('abcdefghijklmnopqrstuvwxyz0123456789') | {'-', '=', '[', ']', ';', "'", '\\', ',', '.', '/', 'grv', '102d', 'spc'}
TYPING_ALIASES = {'@dz', '@dy', '@ue', '@oe', '@ae', '@ss', '@min', '@dgr'}


def toks(s):
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c.isspace():
            i += 1; continue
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


def main():
    full = open(CFG).read()
    if START not in full or END not in full:
        sys.exit('Marker für den generierten Bereich fehlen in ' + CFG)
    head = full[:full.index(START)]
    src = re.sub(r';;[^\n]*', '', head)
    layers, aliases, defsrc = {}, {}, None
    for f in toks(src):
        t = toks(f[1:-1])
        if t[0] == 'deflayer': layers[t[1]] = t[2:]
        elif t[0] == 'defsrc': defsrc = t[1:]
        elif t[0] == 'defalias': aliases.update(zip(t[1::2], t[2::2]))
    assert defsrc and len(defsrc) == sum(ROWS), 'defsrc hat unerwartete Länge'
    idx = {k: i for i, k in enumerate(defsrc)}

    def is_mod_or_layer(e):
        if e in ('_', 'XX') or e in ('lsft', 'rsft', 'lctl', 'rctl', 'lalt', 'ralt', 'lmet', 'rmet'):
            return True
        if e.startswith('@'):
            d = aliases.get(e[1:], '')
            return any(w in d for w in ('layer-', 'one-shot', 'tap-hold', 'virtualkey', 'tap-dance'))
        return False

    def fmt(name, entries, comment):
        out, i = [f';; {comment}', f'(deflayer {name}'], 0
        for n in ROWS:
            out.append('  ' + ' '.join(entries[i:i + n])); i += n
        out.append(')')
        return '\n'.join(out)

    blocks, vks = [], []

    PFX = {'S': 'lsft', 'RA': 'ralt', 'C': 'lctl', 'A': 'lalt', 'M': 'lmet', 'AG': 'ralt'}

    def flat(e):
        """Alias/Kombination (z. B. @lbr = RA-8) in einzelne Tasten auflösen:
        Kanata verträgt Tastenkombinationen nicht verschachtelt in multi."""
        if e.startswith('@'): e = aliases.get(e[1:], e)
        if e.startswith('(unicode '): return f'(macro {e})'   # Unicode geht in multi nur als Makro
        if e.startswith('(multi lsft '): return e[len('(multi '):-1]
        m = re.fullmatch(r'((?:(?:S|RA|C|A|M|AG)-)+)(.+)', e)
        if m and not e.startswith('('):
            mods = [PFX[x] for x in m.group(1).rstrip('-').split('-')]
            return ' '.join(mods + [m.group(2)])
        return e

    def counter(prefix, entries_a, entries_b, comment):
        """Zähler: Ebene a = noch 2 Zeichen, Ebene b = noch 1 Zeichen. Esc bricht ab."""
        va, vb = f'vk-{prefix}a', f'vk-{prefix}b'
        vks.extend([f'  {va} (layer-while-held {prefix}a)', f'  {vb} (layer-while-held {prefix}b)'])
        stop = f'(multi (on-press release-virtualkey {va}) (on-press release-virtualkey {vb}))'
        A = ['XX' if e == 'XX' else f'(multi {flat(e)} (on-press release-virtualkey {va}) (on-press press-virtualkey {vb}))' if e else '_' for e in entries_a]
        Bn = ['XX' if e == 'XX' else f'(multi {flat(e)} (on-press release-virtualkey {vb}))' if e else '_' for e in entries_b]
        A[idx['esc']] = Bn[idx['esc']] = stop
        blocks.append(fmt(f'{prefix}a', A, f'{comment} – noch 2 Zeichen'))
        blocks.append(fmt(f'{prefix}b', Bn, f'{comment} – noch 1 Zeichen'))

    for name, (partners, lock) in MODLAYERS.items():
        L = layers[name]
        chars = ['XX' if e == 'XX' else None if is_mod_or_layer(e) else e for e in L]   # XX bleibt gesperrt
        counter(f'{name}-2', chars, chars, f'{name}: 2× getippt')
        held = list(L)
        for p in partners: held[idx[p]] = lock
        blocks.append(fmt(f'{name}-held', held, f'{name}: gehalten – andere Taste derselben Art stellt fest'))
    for base in SHIFTBASES:
        B = layers[base]
        chars = [f'(multi lsft {e})' if (e in TYPING or e in TYPING_ALIASES) else None for e in B]
        counter(f'sh2-{base}-', chars, chars, f'{base}: Shift 2× getippt')
        held = ['_'] * len(B)
        for p in (('lsft', 'm') if base == 'noted-shift' else ('lsft', 'rsft')): held[idx[p]] = 'caps'   # Noted⇧: Shift = links + Daumen (M), rechts ist Maus
        blocks.append(fmt(f'shheld-{base}', held, f'{base}: Shift gehalten – anderes Shift = Caps Lock'))
    blocks.insert(0, '(defvirtualkeys\n' + '\n'.join(vks) + '\n)')

    new = head + START + '\n\n' + '\n\n'.join(blocks) + '\n' + END + '\n'
    if new != full:
        open(CFG, 'w').write(new)
        print(f'{len(blocks)} Hilfsebenen neu erzeugt.')
    else:
        print('Hilfsebenen bereits aktuell.')


if __name__ == '__main__':
    main()
