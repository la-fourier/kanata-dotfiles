#!/usr/bin/python3 -I
"""Minimaler Wayland-Client: virtuelle Tastatur (zwp_virtual_keyboard_v1), tippt Zeichen.
Aufruf: vkbd.py <pause_ms> <zeichen...>   (Layout "de", Zeichen wie von Kanata erzeugt)"""
import os, socket, struct, subprocess, sys, time, array, tempfile

DE = {**{c: k for c, k in zip("qwertzuiop", [16,17,18,19,20,21,22,23,24,25])},
      **{c: k for c, k in zip("asdfghjkl", range(30, 39))},
      **{c: k for c, k in zip("yxcvbnm", [44,45,46,47,48,49,50])},
      "ü": 26, "+": 27, "ö": 39, "ä": 40, "#": 43, ",": 51, ".": 52, "-": 53, "ß": 12, "<": 86,
      " ": 57, "\x1b": 1}

sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
sock.connect(os.path.join(os.environ["XDG_RUNTIME_DIR"], os.environ["WAYLAND_DISPLAY"]))
nid = [1]
def new(): nid[0] += 1; return nid[0]
def s(x):
    b = x.encode() + b"\0"; b += b"\0" * (-len(b) % 4)
    return struct.pack("<I", len(x) + 1) + b
def send(obj, op, payload=b"", fds=()):
    msg = struct.pack("<IHH", obj, op, 8 + len(payload)) + payload
    anc = [(socket.SOL_SOCKET, socket.SCM_RIGHTS, array.array("i", fds))] if fds else []
    sock.sendmsg([msg], anc)

buf = b""
def read_events(until_callback):
    global buf
    while True:
        while len(buf) >= 8:
            obj, op, size = struct.unpack("<IHH", buf[:8])
            if len(buf) < size: break
            body, buf = buf[8:size], buf[size:]
            yield obj, op, body
            if obj == until_callback and op == 0: return
        buf += sock.recv(65536)

reg = new(); send(1, 1, struct.pack("<I", reg))
cb = new(); send(1, 0, struct.pack("<I", cb))
globs = {}
for obj, op, body in read_events(cb):
    if obj == reg and op == 0:
        name, = struct.unpack("<I", body[:4]); ln, = struct.unpack("<I", body[4:8])
        iface = body[8:8 + ln - 1].decode(); ver, = struct.unpack("<I", body[8 + ((ln + 3) & ~3):][:4])
        globs[iface] = (name, ver)
def bind(iface, ver):
    o = new(); send(reg, 0, struct.pack("<I", globs[iface][0]) + s(iface) + struct.pack("<II", ver, o)); return o
seat = bind("wl_seat", 1)
mgr = bind("zwp_virtual_keyboard_manager_v1", 1)
kbd = new(); send(mgr, 0, struct.pack("<II", seat, kbd))
km = subprocess.run(["xkbcli", "compile-keymap", "--layout", "de"], capture_output=True).stdout + b"\0"
f = tempfile.TemporaryFile(); f.write(km); f.flush()
send(kbd, 0, struct.pack("<II", 1, len(km)), fds=[f.fileno()])
cb = new(); send(1, 0, struct.pack("<I", cb)); list(read_events(cb))

pause = int(sys.argv[1]) / 1000
t = 0
for ch in "".join(sys.argv[2:]).replace("ESC", "\x1b"):
    time.sleep(pause)
    k = DE[ch]
    for st in (1, 0):
        t += 10; send(kbd, 1, struct.pack("<III", t, k, st))
    cb = new(); send(1, 0, struct.pack("<I", cb)); list(read_events(cb))
time.sleep(0.3)
