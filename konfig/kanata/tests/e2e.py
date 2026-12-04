#!/usr/bin/python3 -I
"""End-to-end-Test (Aufruf: /usr/bin/python3 -I konfig/kanata/tests/e2e.py, ca. 3 min): virtuelle Tastatur -> kanata -> abgefangene Ausgabe -> xkb 'de' -> Zeichen."""
import os, re, sys, time, fcntl, struct, select, subprocess, ctypes, glob, unicodedata, signal
CFG = os.environ.get('KBD_CFG') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'profile', 'jhns-noted.kbd')
CODES = {'esc':1,**{str(i):i+1 for i in range(1,10)},'0':11,'-':12,'=':13,'bspc':14,'tab':15,'q':16,'w':17,'e':18,'r':19,'t':20,'y':21,'u':22,'i':23,'o':24,'p':25,'[':26,']':27,'ret':28,'lctl':29,'a':30,'s':31,'d':32,'f':33,'g':34,'h':35,'j':36,'k':37,'l':38,';':39,"'":40,'grv':41,'lsft':42,'\\':43,'z':44,'x':45,'c':46,'v':47,'b':48,'n':49,'m':50,',':51,'.':52,'/':53,'rsft':54,'lalt':56,'spc':57,'caps':58,**{f'f{i}':58+i for i in range(1,11)},'f11':87,'f12':88,'102d':86,'ralt':100,'home':102,'up':103,'pgup':104,'left':105,'rght':106,'end':107,'down':108,'pgdn':109,'ins':110,'del':111,'lmet':125}
# ---------- uinput ----------
UI_SET_EVBIT, UI_SET_KEYBIT, UI_DEV_SETUP, UI_DEV_CREATE, UI_DEV_DESTROY = 0x40045564, 0x40045565, 0x405c5503, 0x5501, 0x5502
EVIOCGRAB = 0x40044590
NAME = b'jhns-e2e-testkbd'
ui = os.open('/dev/uinput', os.O_WRONLY | os.O_NONBLOCK)
fcntl.ioctl(ui, UI_SET_EVBIT, 1)
for c in range(1, 200): fcntl.ioctl(ui, UI_SET_KEYBIT, c)
fcntl.ioctl(ui, UI_DEV_SETUP, struct.pack('HHHH80sI', 3, 0x1234, 0x5678, 1, NAME, 0))
fcntl.ioctl(ui, UI_DEV_CREATE)
time.sleep(0.5)
def find(namepart):
    for p in glob.glob('/sys/class/input/event*/device/name'):
        if namepart in open(p).read(): return '/dev/input/' + p.split('/')[4]
src = find('jhns-e2e-testkbd')
cfg = open(CFG).read().replace('/dev/input/by-id/usb-Microsoft_Surface_Type_Cover-event-kbd', src)
os.makedirs(os.path.expanduser('~/.cache/kanata-test'), exist_ok=True)
tmp = os.path.expanduser('~/.cache/kanata-test/test.kbd'); open(tmp, 'w').write(cfg)
before = set(glob.glob('/dev/input/event*'))
kp = subprocess.Popen(['kanata', '--cfg', tmp, '--nodelay', '--port', '5839'], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
out = None
for _ in range(60):
    time.sleep(0.1)
    for p in glob.glob('/sys/class/input/event*/device/name'):
        node = '/dev/input/' + p.split('/')[4]
        if node not in before and 'kanata' in open(p).read().lower(): out = node
    if out: break
if not out:
    kp.kill(); print('kanata-Ausgabegerät nicht gefunden', kp.stderr.read().decode()[-800:]); sys.exit(1)
of = os.open(out, os.O_RDONLY | os.O_NONBLOCK)
fcntl.ioctl(of, EVIOCGRAB, 1)          # Ausgabe exklusiv abfangen -> nichts erreicht den Desktop
time.sleep(0.8)
def ev(t, c, v): os.write(ui, struct.pack('llHHi', 0, 0, t, c, v))
def key(c, v): ev(1, CODES[c], v); ev(0, 0, 0)
# ---------- xkb 'de' ----------
X = ctypes.CDLL('libxkbcommon.so.0')
class Names(ctypes.Structure): _fields_ = [(n, ctypes.c_char_p) for n in ('rules','model','layout','variant','options')]
X.xkb_context_new.restype = ctypes.c_void_p; X.xkb_keymap_new_from_names.restype = ctypes.c_void_p; X.xkb_state_new.restype = ctypes.c_void_p
X.xkb_keymap_new_from_names.argtypes = [ctypes.c_void_p, ctypes.POINTER(Names), ctypes.c_int]; X.xkb_state_new.argtypes = [ctypes.c_void_p]
X.xkb_state_update_key.argtypes = [ctypes.c_void_p, ctypes.c_uint, ctypes.c_int]
X.xkb_state_key_get_one_sym.argtypes = [ctypes.c_void_p, ctypes.c_uint]; X.xkb_state_key_get_one_sym.restype = ctypes.c_uint
X.xkb_keysym_get_name.argtypes = [ctypes.c_uint, ctypes.c_char_p, ctypes.c_size_t]
X.xkb_state_key_get_utf8.argtypes = [ctypes.c_void_p, ctypes.c_uint, ctypes.c_char_p, ctypes.c_size_t]
ctx = X.xkb_context_new(0)
km = X.xkb_keymap_new_from_names(ctx, ctypes.byref(Names(b'evdev', b'pc105', b'de', b'', b'')), 0)
st = X.xkb_state_new(km)
MODS = {29, 42, 54, 56, 100, 125, 97}
held = set()
def drain(wait=0.12):
    """Ausgabe lesen und in Zeichen/Tastennamen übersetzen."""
    res = []; end = time.time() + wait
    while True:
        r, _, _ = select.select([of], [], [], max(0, end - time.time()))
        if not r: break
        data = os.read(of, 24 * 64)
        for i in range(0, len(data), 24):
            _, _, t, c, v = struct.unpack('llHHi', data[i:i+24])
            if t == 2:
                REL = {(0,1):'Maus→',(0,-1):'Maus←',(1,1):'Maus↓',(1,-1):'Maus↑',(8,1):'Rad↑',(8,-1):'Rad↓',(6,1):'Rad→',(6,-1):'Rad←'}
                nm = REL.get((c, 1 if v > 0 else -1))
                if nm and (not res or res[-1] != nm): res.append(nm)
                continue
            if t != 1: continue
            if c in (272, 273, 274):
                if v == 1: res.append({272:'Linksklick',273:'Rechtsklick',274:'Mittelklick'}[c])
                continue
            if v == 1:
                if c in MODS: held.add(c)
                elif c not in MODS:
                    sym = X.xkb_state_key_get_one_sym(st, c + 8)
                    b = ctypes.create_string_buffer(64); X.xkb_keysym_get_name(sym, b, 64); name = b.value.decode()
                    u = ctypes.create_string_buffer(16); X.xkb_state_key_get_utf8(st, c + 8, u, 16); ch = u.value.decode()
                    ctrl = held & {29, 97}; sup = 125 in held; alt = 56 in held
                    pre = ('Shift+' if (held & {42,54}) and (not ch or ord(ch[0]) < 32) else '') + ('Strg+' if ctrl else '') + ('Super+' if sup else '') + ('Alt+' if alt else '')
                    if pre: res.append(pre + (name if not ch or ord(ch[0]) < 32 else ch))
                    else: res.append(ch if ch and ord(ch[0]) >= 32 and ch != ' ' else name)
            elif v == 0: held.discard(c)
            X.xkb_state_update_key(st, c + 8, 1 if v == 1 else 0) if v in (0, 1) else None
    # Tottaste + Leertaste -> Zeichen; Unicode-Eingabe (Strg+Shift+U hex space) dekodieren
    s = []; i = 0
    while i < len(res):
        x = res[i]
        if x.startswith('dead_') and i + 1 < len(res) and res[i+1] == 'space':
            s.append({'dead_circumflex': '^', 'dead_grave': '`', 'dead_acute': '´'}.get(x, x)); i += 2; continue
        if x in ('Strg+U', 'Strg+u'):
            j = i + 1; hexs = ''
            while j < len(res) and re.fullmatch(r'[0-9a-fA-F]', res[j]): hexs += res[j]; j += 1
            if j < len(res) and res[j] in ('space', 'Return'): j += 1
            s.append(chr(int(hexs, 16)) if hexs else '?U'); i = j; continue
        s.append(x); i += 1
    return s
def tap(k, pause=0.03): key(k, 1); time.sleep(pause); key(k, 0); time.sleep(pause)
def hold(mods, k):
    for m in mods: key(m, 1); time.sleep(0.03)
    tap(k)
    for m in reversed(mods): key(m, 0); time.sleep(0.03)
    time.sleep(0.03)
def oneshot(m, k):
    tap(m, 0.03); time.sleep(0.05); tap(k)
# ---------- Erwartung aus offiziellem xkb de(noted) ----------
SYM = open('/usr/share/X11/xkb/symbols/de').read()
def blk(n): return re.search(r'xkb_symbols "%s" \{(.*?)\n\};' % n, SYM, re.S).group(1)
def keys(b): return {k: [x.strip() for x in v.split(',')] for k, v in re.findall(r'key <(\w+)>\s*\{\s*\[([^\]]*)\]', b)}
nb, nn = keys(blk('neo_base')), keys(blk('noted')); XK = {}
for k in set(nb) | set(nn):
    b = nb.get(k, ['NoSymbol'] * 8); n = nn.get(k); XK[k] = [(n[i] if n and n[i] != 'NoSymbol' else b[i]) for i in range(8)]
def char(sym):
    if sym in ('NoSymbol', 'VoidSymbol'): return None
    m = {'KP_Add':'+','KP_Subtract':'-','KP_Divide':'/','KP_Multiply':'*','KP_Separator':',','KP_Decimal':'.','U2212':'-','Prior':'Prior','Next':'Next','Undo':'Strg+y','dead_acute':'´','dead_grave':'`','dead_circumflex':'^'}
    if sym in m: return m[sym]
    if re.fullmatch(r'KP_\d', sym): return sym[3]
    if re.fullmatch(r'U[0-9A-F]{4}', sym): return chr(int(sym[1:], 16))
    if sym.startswith('Greek_'):
        n = sym[6:]
        if n == 'finalsmallsigma': return 'ς'
        kind = 'CAPITAL' if n[:1].isupper() and n.upper() == n else 'SMALL'
        return unicodedata.lookup(f'GREEK {kind} LETTER ' + n.lower().replace('lambda', 'lamda').upper())
    try:
        ks = X.xkb_keysym_from_name(sym.encode(), 0); X.xkb_keysym_to_utf32.restype = ctypes.c_uint
        u = X.xkb_keysym_to_utf32(ks)
        if u >= 32: return chr(u)
    except Exception: pass
    return sym
X.xkb_keysym_from_name.argtypes = [ctypes.c_char_p, ctypes.c_int]; X.xkb_keysym_from_name.restype = ctypes.c_uint
RARE = set('ª º № · £ ¤ ¡ ¿ ¹ ² ³ › ‹ ¢ ¥ ‚ ‘ ’ ₁ ₂ ₃ ♀ ♂ ⚥ ϰ ⟨ ⟩ ₀ ‑'.split())
def geo(rows):
    g = {}
    for p, ks in rows.items():
        for i, k in enumerate(ks.split()): g[f'{p}{i+1:02d}'] = k
    return g
UN = geo({'AD': 'q w e r t y u i o p [ ]', 'AC': 'a s d f g h j k l ;', 'AB': 'z x c v b n m , . /'}); UN['SPCE'] = 'spc'
SH = geo({'AD': '2 3 4 5 6 7 8 9 0 - = bspc', 'AC': 'w e r t y u i o p [', 'AB': "s d f g h j k l ; '"}); SH['SPCE'] = 'n'
fails = []; total = 0; skipped = 0
def norm(got):
    """kanata sendet (unicode X) als Strg+Shift+U <hex> Leertaste, Tottasten als dead_… + Leertaste: zu Zeichen zusammenfassen."""
    if got and got[0].startswith('Shift+Strg+U') and 'space' in got:
        h = ''.join(got[:got.index('space')]).replace('Shift+Strg+U', '')
        try: return [chr(int(h, 16))] + got[got.index('space') + 1:]
        except ValueError: return got
    if got[:2] == ['Shift+dead_grave', 'space']: return ['`'] + got[2:]
    if got[:1] == ['Strg+z'] and False: return got
    return got
def run(title, g, lvl, how):
    global total, skipped
    bad = []
    for xk, slot in g.items():
        exp = char(XK[xk][lvl])
        if exp is None: continue
        if exp in RARE: skipped += 1; continue
        if xk == 'SPCE' and lvl in (0, 2, 3, 6): continue
        how(slot); got = norm(drain())
        g1 = got[0] if len(got) == 1 else ' '.join(got) if got else '∅'
        e = {'Prior': 'Prior', 'Next': 'Next', 'BackSpace': 'BackSpace', 'Strg+y': 'Strg+z'}.get(exp, exp)   # Rückgängig: de-Taste z sendet kanata als C-y (US-Position), erscheint als Strg+z
        total += 1
        if g1 != e and not (len(e) > 1 and g1 == e): bad.append(f'{slot}: soll {e!r} ist {g1!r}')
    print(f'  {title}: {"OK" if not bad else str(len(bad)) + " FEHLER"}')
    for b in bad: print('     ', b)
    fails.extend(bad)
drain(0.3)
def chk(t, got, exp): print(f'  {t:<46} -> {got}  {"OK" if got == exp else "FEHLER soll " + str(exp)}')
print('== Noted (normal)  [F7 einmal]'); tap('f7'); drain()
run('Ebene 1 (tippen)', UN, 0, lambda k: tap(k))
run('Ebene 3 (Caps halten)', UN, 2, lambda k: hold(['caps'], k))
run("Ebene 3 (Ä halten)", UN, 2, lambda k: hold(["'"], k))
run('Ebene 3 (Caps antippen = One-Shot)', UN, 2, lambda k: oneshot('caps', k))
run('Ebene 4 (< halten)', UN, 4, lambda k: hold(['102d'], k))
run('Ebene 4 (AltGr halten)', UN, 4, lambda k: hold(['ralt'], k))
run('Ebene 5 Griechisch (Caps+Shift halten)', UN, 3, lambda k: hold(['caps', 'lsft'], k))
tap("'", 0.05); print('  Ä antippen allein ->', drain() or '∅ (richtig: One-Shot, kein Zeichen)'); tap('e'); drain()
tap('\\', 0.03); tap('spc'); print('  # antippen + Leertaste ->', drain())
hold(['\\'], 'j'); print('  # halten + J (soll Left) ->', drain())
print('== Mehrfach-Tippen (Noted normal)')
def nt0(k, n):
    for _ in range(n): tap(k, 0.03); time.sleep(0.04)
    time.sleep(0.4)
nt0("'",2); drain(); [tap(k) for k in 'eee']; g=drain(0.3); print('  Ä 2×, dann E E E ->', g, 'OK' if g==['[','[','u'] else 'FEHLER')
key('caps',1); time.sleep(0.05); tap("'"); key('caps',0); time.sleep(0.1); drain(); [tap(k) for k in 'ee']; g=drain(0.3); print('  Caps+Ä = Mod3 fest, E E ->', g, 'OK' if g==['[','['] else 'FEHLER')
nt0('caps',3); drain(); tap('e'); g=drain(0.3); print('  Caps 3× = aus, E ->', g, 'OK' if g==['u'] else 'FEHLER')
nt0('102d',2); drain(); [tap(k) for k in 'uuu']; g=drain(0.3); print('  < 2× (Mod4), U U U ->', g, 'OK' if g==['7','7','b'] else 'FEHLER')
print('== Noted⇧  [F7 noch einmal]'); tap('f7'); drain()
run('Ebene 1 (tippen)', SH, 0, lambda k: tap(k))
run('Ebene 3 (Caps halten)', SH, 2, lambda k: hold(['caps'], k))
run('Ebene 3 (Komma halten)', SH, 2, lambda k: hold([','], k))
run('Ebene 3 (Komma antippen)', SH, 2, lambda k: oneshot(',', k))
run('Ebene 4 (. halten)', SH, 4, lambda k: hold(['.'], k))
run('Ebene 5 Griechisch (/ halten)', SH, 3, lambda k: hold(['/'], k))
run('Ebene 5 Griechisch (Mod3 Komma + Shift-Daumen M halten)', SH, 3, lambda k: hold([',', 'm'], k))
run('Ebene 5 Griechisch (Mod3 Komma + linkes Shift halten)', SH, 3, lambda k: hold([',', 'lsft'], k))
run('Ebene 6 Mathematik (Mod3 Komma + Mod4 Punkt halten)', SH, 6, lambda k: hold([',', '.'], k))
run('Ebene 6 Mathematik (Mod4 Punkt + Mod3 Komma halten)', SH, 6, lambda k: hold(['.', ','], k))
tap('x'); time.sleep(0.05); tap('e'); g = drain(0.4); print('  X ist gesperrt, E ->', g, 'OK' if g == ['s'] else 'FEHLER')
tap('c'); time.sleep(0.05); tap('e'); print('  C antippen (Alt-One-Shot) + E ->', drain(0.4))
tap('v'); time.sleep(0.05); tap('e'); g = drain(0.4); print('  V antippen (Super-One-Shot) + E ->', g, 'OK' if g == ['Super+s'] else 'FEHLER')
tap('m'); time.sleep(0.05); tap('e'); g = drain(0.4); print('  M antippen (Shift-One-Shot) + E ->', g, 'OK' if g == ['S'] else 'FEHLER')
for t, k, e in (('1', '1', 'Escape'), ('Q', 'q', 'Tab'), ('+', ']', 'BackSpace'), ('#', '\\', 'Return'), ('N', 'n', 'space')):
    tap(k); g = drain(); print(f'  {t} -> {g}  {"OK" if g == [e] else "FEHLER soll " + e}')
for t, k in (('^', 'grv'), ('Tab', 'tab'), ('Enter', 'ret')):
    tap(k); chk(f'  {t} ist stumm (nur verschobene Taste gilt)', drain(), [])
hold(['z'], 'i'); print('  Y halten + I (soll Left) ->', drain())
hold(['z', 'r'], 'i'); print('  Y halten + R + I (soll Shift+Left: markieren) ->', drain())
hold(['102d'], '2'); print('  < halten + 2 (soll Super+Shift+q) ->', drain())
hold(['102d'], 'w'); print('  < halten + W (soll Super+1) ->', drain())
hold(['b'], 'r'); print('  B halten (Strg) + R-Taste (soll Strg+i) ->', drain())
def sup(n):
    for _ in range(n): tap('lmet', 0.03); time.sleep(0.04)
    time.sleep(0.45)
def nt(k, n):
    for _ in range(n): tap(k, 0.03); time.sleep(0.04)
    time.sleep(0.4)
def both(h, t):
    key(h,1); time.sleep(0.05); tap(t); key(h,0); time.sleep(0.1)
def seq(ks):
    for k in ks: tap(k)
    return drain(0.3)
print('== Mehrfach-Tippen (Noted⇧)')
nt('lsft',1); drain(); chk('  Shift 1×, dann E E E', seq('eee'), ['S','s','s'])
nt('lsft',2); drain(); chk('  Shift 2×, dann E E E', seq('eee'), ['S','S','s'])
nt('m',2); drain(); chk('  Daumen-Shift (M) 2×, dann E E E', seq('eee'), ['S','S','s'])
nt('lsft',3); drain(); chk('  Shift 3× = Caps Lock, E E', seq('ee'), ['S','S'])
nt('lsft',3); drain(); chk('  Shift 3× nochmal = aus, E', seq('e'), ['s'])
both('lsft','m'); drain(); chk('  beide Shift = Caps Lock, E', seq('e'), ['S'])
both('m','lsft'); drain(); chk('  beide Shift nochmal = aus, E', seq('e'), ['s'])
nt(',',1); drain(); chk('  Mod3 (,) 1×, dann R R', seq('rr'), ['{','i'])
nt(',',2); drain(); chk('  Mod3 (,) 2×, dann R R R', seq('rrr'), ['{','{','i'])
nt('caps',2); drain(); chk('  Mod3 (Caps) 2×, dann R R R', seq('rrr'), ['{','{','i'])
nt(',',3); drain(); chk('  Mod3 3× = fest, R R R', seq('rrr'), ['{','{','{'])
nt(',',3); drain(); chk('  Mod3 3× nochmal = aus, R', seq('r'), ['i'])
both('caps',','); drain(); chk('  Caps+, zusammen = Mod3 fest, R R', seq('rr'), ['{','{'])
both(',','caps'); drain(); chk('  ,+Caps nochmal = aus, R', seq('r'), ['i'])
nt(',',2); drain(); chk('  Mod3 2×, dann 6 6 (^ als Makro)', seq('66'), ['^','^'])
nt(',',2); drain(); g=seq('22'); print('  ROH Mod3 2× + 2 2:', g)
nt('.',2); drain(); chk('  Mod4 (.) 2×, dann 8 8 8', seq('888'), ['7','7','b'])
both('.','ralt'); drain(); chk('  . + AltGr zusammen = Mod4 fest, 8 9', seq('89'), ['7','8'])
nt('.',3); drain(); chk('  Mod4 3× = wieder aus, 8', seq('8'), ['b'])
key(',',1); time.sleep(0.03); tap('r'); tap('w'); key(',',0); time.sleep(0.1); chk('  Komma halten + R W (normal halten)', drain(), ['{','\\'])
print('== Feste Modi (Noted⇧)')
sup(4); drain(); tap('i'); chk('4× Super, dann I', drain(), ['Left'])
tap('9'); chk('  9', drain(), ['Up'])
hold(['r'], 'p'); chk('  R halten + P (markieren)', drain(), ['Shift+Right'])
tap('g'); chk('  G (kopieren)', drain(), ['Strg+c'])
tap('1'); drain(); tap('i'); chk('1 = raus, dann I (soll Buchstabe t)', drain(), ['t'])
sup(3); drain(); tap('w'); chk('3× Super, dann W', drain(), ['Super+1'])
tap('i'); chk('  I (Fokus links)', drain(), ['Super+Left'])
hold(['b'], 'i'); chk('  Strg-Daumen B halten + I (Größe ändern)', drain(), ['Strg+Super+Left'])
hold(['lsft'], 'w'); chk('  Shift + W (Fenster auf WS1)', drain(), ['Super+!'])
sup(3); drain(); tap('w'); chk('3× Super nochmal = raus, dann W (soll c)', drain(), ['c'])
sup(4); drain(); sup(3); drain(); tap('o'); chk('4× dann 3× (Wechsel NAV→FENSTER), O', drain(), ['Super+Down'])
sup(4); drain(); tap('o'); chk('  4× = direkt in NAV, O', drain(), ['Down'])
sup(4); drain(); tap('o'); chk('  4× nochmal = raus, O (soll n)', drain(), ['n'])
key('lmet',1); time.sleep(0.03); tap('\\'); key('lmet',0); time.sleep(0.05); chk('Super halten + # (Noted⇧-Enter, sofort Super+Return)', drain(), ['Super+Return'])
tap('lmet'); time.sleep(0.5); tap('e'); chk('Super 1× antippen, dann E (normal: s)', drain(), ['Super+Super_L', 's'] if False else drain() or ['s'])
print('== Neu: Fenster-Modus ohne Pfeiltasten')
sup(3); drain()
tap('k'); chk('  K = Workspace zurück', drain(), ['Super+Prior'])
tap('\''); chk('  Ö... (Taste Ä) = schmaler', drain(), ['Super+-'])
tap(';'); chk('  Ö = Workspace vor', drain(), ['Super+Next'])
hold(['lsft'], 'k'); chk('  Shift+K = Fenster mit zum vorigen WS', drain(), ['Shift+Super+Prior'])
tap('l'); chk('  L = Scratchpad', drain(), ['Super+z'])
tap('-'); chk('  ß = Fokus schwebend/gekachelt', drain(), ['Super+ '])
hold(['c'], '['); chk('  Alt-Daumen + Ü = Zoom (Scroll)', drain(), ['Super+Alt++'])
hold(['b'], 'p'); chk('  Strg-Daumen B + P = breiter', drain(), ['Strg+Super+Right'])
sup(3); drain()
print('== Neu: Maus-Modus (2× Super)')
sup(2); drain()
key('i',1); time.sleep(0.25); key('i',0); chk('  I halten = Zeiger links', drain(0.3)[:1], ['Maus←'])
key('9',1); time.sleep(0.25); key('9',0); chk('  9 halten = Zeiger hoch', drain(0.3)[:1], ['Maus↑'])
tap('t'); chk('  T = Linksklick', drain(), ['Linksklick'])
tap('e'); chk('  E = Rechtsklick', drain(), ['Rechtsklick'])
key('7',1); time.sleep(0.2); key('7',0); chk('  7 = Rad hoch', drain(0.3)[:1], ['Rad↑'])
key('u',1); time.sleep(0.2); key('u',0); chk('  U = Rad runter', drain(0.3)[:1], ['Rad↓'])
tap('1'); drain(); tap('i'); chk('  1 = raus, I tippt wieder t', drain(), ['t'])
def ctl(n, k='lctl'):
    for _ in range(n): tap(k, 0.03); time.sleep(0.04)
    time.sleep(0.45)
print('== Neu: F-Tasten-Modus (2× Strg)')
ctl(2); drain()
tap('2'); chk('  2 = F1', drain(), ['F1'])
tap('-'); chk('  ß = F10', drain(), ['F10'])
tap('k'); chk('  K = F1 (Block)', drain(), ['F1'])
tap('p'); chk('  P = F6 (Block)', drain(), ['F6'])
tap('n'); chk('  Leertasten-Daumen N = F10', drain(), ['F10'])
hold(['e'], 'i'); chk('  E halten (Alt) + I = Alt+F4', drain(), ['Alt+F4'])
ctl(2); drain(); tap('2'); chk('  2× Strg nochmal = raus, 2 tippt z', drain(), ['z'])
ctl(2, 'b'); drain(); tap('o'); chk('  2× Daumen-Strg (B), O = F5', drain(), ['F5'])
tap('1'); drain(); tap('o'); chk('  1 = raus, O tippt n', drain(), ['n'])
key('lctl',1); time.sleep(0.03); tap('d'); key('lctl',0); time.sleep(0.05); chk('Strg halten + D-Taste (sofort Strg+x)', drain(), ['Strg+x'])
tap('b'); time.sleep(0.05); tap('e'); chk('B antippen (One-Shot-Strg), dann E = Strg+s', drain(0.5), ['Strg+s'])
tap('f7'); drain(); tap('q'); print('== QWERTZ [F7]: Q ->', drain())
nt('lsft',2); drain(); chk('  QWERTZ: Shift 2×, A A A', seq('aaa'), ['A','A','a'])
sup(2); drain(); tap('i'); chk('  QWERTZ: 2× Super (MAUS), dann I', drain(0.3)[:1], ['Maus←'])
sup(2); drain(); tap('i'); chk('  QWERTZ: 2× nochmal = raus, I', drain(), ['i'])
sup(2); drain(); tap('j'); chk('  MAUS J = Zeiger springen (Super+Alt+Shift+J)', drain(0.3), ['Super+Alt+J'])
tap('i'); chk('  danach MAUS verlassen: I tippt i', drain(), ['i'])
import socket as _s
with _s.create_connection(('127.0.0.1', 5839), timeout=2) as c: c.sendall(b'{"ActOnFakeKey":{"name":"vk-maus","action":"Press"}}\n')
time.sleep(0.3); drain(); tap('i'); chk('  Skript schaltet per TCP zurück: I = Maus←', drain(0.3)[:1], ['Maus←'])
tap('1'); drain(); tap('i'); chk('  1 = raus, I', drain(), ['i'])
for _k, _n in (('s', 'S = Fenster verschieben'), ('d', 'D = Größe'), ('f', 'F = Ziehen')):
    sup(2); drain(); tap(_k); drain(0.3); sup(2); drain(0.3); tap('r'); chk(f'  MAUS {_n} an, 2× Super raus: nichts hängt', drain(0.3), ['r'])
print(f'\nGESAMT: {total} Tasten geprüft, {len(fails)} Fehler, {skipped} seltene Zeichen nicht belegt')
fcntl.ioctl(of, EVIOCGRAB, 0); os.close(of); kp.send_signal(signal.SIGTERM); kp.wait(5)
fcntl.ioctl(ui, UI_DEV_DESTROY); os.close(ui)
