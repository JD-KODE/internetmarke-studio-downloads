"""Windows CI: inspect this German Inno wizard, stopping on the optional Versandstudio page."""
import ctypes as c
from ctypes import wintypes as w
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import time
import zlib


user, kernel, gdi = (c.WinDLL(name, use_last_error=True) for name in ('user32', 'kernel32', 'gdi32'))
HWND, PTR, DWORD = w.HWND, c.c_void_p, w.DWORD
CALLBACK = c.WINFUNCTYPE(w.BOOL, HWND, w.LPARAM)
BM_CLICK, BM_GETCHECK, WM_GETTEXT = 0xF5, 0xF0, 0xD


def api(fn, result, *args):
    fn.restype, fn.argtypes = result, args
    return fn


class Process(c.Structure):
    _fields_ = [('size', DWORD), ('use', DWORD), ('pid', DWORD), ('heap', PTR),
                ('mod', DWORD), ('threads', DWORD), ('parent', DWORD), ('priority', w.LONG),
                ('flags', DWORD), ('exe', w.WCHAR * 260)]


def descendants(pid):
    # Inno's loader starts a temporary child executable for the actual wizard.
    snap = api(kernel.CreateToolhelp32Snapshot, PTR, DWORD, DWORD)(2, 0)
    if snap == PTR(-1).value:
        raise c.WinError(c.get_last_error())
    parents = {}
    try:
        entry = Process(c.sizeof(Process))
        get = kernel.Process32FirstW
        while api(get, w.BOOL, PTR, PTR)(snap, c.byref(entry)):
            parents[entry.pid] = entry.parent
            get = kernel.Process32NextW
    finally:
        api(kernel.CloseHandle, w.BOOL, PTR)(snap)
    owned = {pid}
    while True:
        children = {p for p, parent in parents.items() if parent in owned} - owned
        if not children:
            return owned
        owned.update(children)


def visible(parent=None):
    handles = []
    callback = CALLBACK(lambda h, _: handles.append(h) or True)
    if parent:
        user.EnumChildWindows(HWND(parent), callback, 0)
    else:
        user.EnumWindows(callback, 0)
    return [h for h in handles if user.IsWindowVisible(HWND(h))]


def kind(h):
    buf = c.create_unicode_buffer(128)
    user.GetClassNameW(HWND(h), buf, len(buf))
    return buf.value.lower()


def message(h, msg, count=0, buf=0):
    result = c.c_size_t()
    send = api(user.SendMessageTimeoutW, w.LPARAM, HWND, w.UINT, w.WPARAM, w.LPARAM, w.UINT, w.UINT, PTR)
    if not send(h, msg, count, buf, 2, 4000, c.byref(result)):
        raise c.WinError(c.get_last_error())
    return result.value


def caption(h):
    buf = c.create_unicode_buffer(512)
    message(h, WM_GETTEXT, len(buf), c.addressof(buf))
    return ' '.join(buf.value.replace('&', '').strip('\ufeff <>').lower().split())


def screenshot(wizard, path):
    # Render only the wizard client area, never read desktop pixels.
    rect, bits = w.RECT(), PTR()
    user.GetClientRect(HWND(wizard), c.byref(rect))
    width, height = rect.right, rect.bottom
    header = struct.pack('<IiiHHIIIIII', 40, width, -height, 1, 32, 0, 0, 0, 0, 0, 0)
    dc = api(gdi.CreateCompatibleDC, PTR, PTR)(None)
    image = api(gdi.CreateDIBSection, PTR, PTR, PTR, w.UINT, PTR, PTR, DWORD)(
        dc, header, 0, c.byref(bits), None, 0)
    select = api(gdi.SelectObject, PTR, PTR, PTR)
    prev = select(dc, image)
    try:
        for flags in (3, 1):  # PW_CLIENTONLY with and without PW_RENDERFULLCONTENT
            if bits and user.PrintWindow(HWND(wizard), PTR(dc), flags):
                gdi.GdiFlush()
                pixels = c.string_at(bits, width * height * 4)
                rgb = bytearray(width * height * 3)
                rgb[0::3], rgb[1::3], rgb[2::3] = pixels[2::4], pixels[1::4], pixels[0::4]
                if len(set(rgb)) > 8:
                    break
        else:
            print('PrintWindow unavailable, checked native controls only')
            return
    finally:
        select(dc, prev)
        gdi.DeleteObject(PTR(image))
        gdi.DeleteDC(PTR(dc))

    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data))
    rows = b''.join(b'\0' + rgb[i:i + 3*width] for i in range(0, len(rgb), 3*width))
    info = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    path.write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', info) + chunk(b'IDAT', zlib.compress(rows)) + chunk(b'IEND', b''))
    print(path.name, width, height)


def inspect(proc, folder):
    deadline = time.monotonic() + 70
    wizard = None
    while not wizard and time.monotonic() < deadline:
        if proc.poll() is not None:
            raise RuntimeError(f'Setup exited early ({proc.returncode})')
        time.sleep(0.15)
        owned = descendants(proc.pid)
        for h in visible():
            pid = DWORD()
            user.GetWindowThreadProcessId(HWND(h), c.byref(pid))
            if pid.value in owned and kind(h) == 'twizardform':
                wizard = h
                break
    if not wizard:
        raise TimeoutError('No wizard belonging to the setup process')

    def wait(label, predicate):
        controls = []
        while time.monotonic() < deadline:
            time.sleep(0.15)
            controls = [(h, kind(h), caption(h)) for h in visible(wizard)]
            for h, cls, text in controls:
                if predicate(cls, text) and user.IsWindowEnabled(HWND(h)):
                    print(label, cls, text[:70])
                    return h
        raise TimeoutError((label, [(cls, text[:60]) for _, cls, text in controls if text]))

    def advance():
        # Never click Install, Finish, or a button identified by position alone.
        next_btn = wait('Weiter', lambda cls, t: cls.endswith('button') and t == 'weiter')
        if caption(next_btn) != 'weiter':
            raise RuntimeError('Wizard changed unexpectedly')
        message(next_btn, BM_CLICK)

    accept = wait('Lizenz', lambda cls, t: 'radio' in cls and t.startswith('ich akzeptiere') and 'nicht' not in t)
    message(accept, BM_CLICK)
    advance()
    wait('Hinweise', lambda cls, t: 'datenschutz' in t and ('edit' in cls or 'memo' in cls))
    advance()
    stats = wait('Statistik', lambda cls, t: ('checkbox' in cls and t.startswith('nutzungsstatistik erlauben'))
                 or ('radio' in cls and t.startswith('ja, nutzung melden')))
    if message(stats, BM_GETCHECK) != 0:
        raise RuntimeError('Statistics unexpectedly preselected')
    screenshot(wizard, folder / 'setup-statistik.png')
    if 'radio' in kind(stats):
        wait('Ablehnen', lambda cls, t: 'radio' in cls and t.startswith('nein, keine nutzung melden'))
    advance()
    shipping = wait('Versandstudio', lambda cls, t: 'checkbox' in cls and t.startswith('versandstudio mitinstallieren'))
    if message(shipping, BM_GETCHECK) != 0:
        raise RuntimeError('Versandstudio unexpectedly preselected')
    screenshot(wizard, folder / 'setup-versandstudio.png')


if __name__ == '__main__':
    user.SetProcessDPIAware()
    setup = Path(sys.argv[1]).resolve(strict=True)
    with tempfile.TemporaryDirectory() as work:
        p = subprocess.Popen([str(setup), '/SP-', '/NORESTART', '/DIR=' + work], cwd=work)
        try:
            inspect(p, setup.parent)
        finally:
            if p.poll() is None:
                subprocess.run(['taskkill.exe', '/PID', str(p.pid), '/T', '/F'], check=True, timeout=15)
                p.wait(timeout=10)
