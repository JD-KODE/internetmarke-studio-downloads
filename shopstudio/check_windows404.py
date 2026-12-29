"""Upgrade with add-on, clean installation with and without add-on, isolated smoke profiles."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import winreg
import zipfile

from windows404 import (config, digest, manifest, fingerprint, VERSION, OLD, OLD_BROWSER,
                        SETUP, ADDON, OUT, ROOT, APP, DIST)


TMP = Path(os.environ['RUNNER_TEMP'])
LOCAL = Path(os.environ['LOCALAPPDATA'])
REG = r'Software\Microsoft\Windows\CurrentVersion\Uninstall\Heimatkraft.Shopstudio_is1'
DATA = LOCAL/'Heimatkraft'/'Shopstudio'


def registration():
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, REG, 0,
                            winreg.KEY_READ | winreg.KEY_WOW64_32KEY) as key:
            return Path(winreg.QueryValueEx(key, 'InstallLocation')[0]), winreg.QueryValueEx(key, 'DisplayVersion')[0]
    except FileNotFoundError:
        return None


def install(target, expect=0):
    with tempfile.TemporaryDirectory() as temp:
        log = Path(temp)/'install.log'
        proc = subprocess.run([str((OUT/SETUP).resolve()), '/CURRENTUSER', '/VERYSILENT' if expect else '/SILENT',
                               '/NORESTART', '/SUPPRESSMSGBOXES', '/DIR='+str(target),
                               '/LOG='+str(log)], timeout=260)
        if proc.returncode != expect:
            if log.is_file():
                print(log.read_text(encoding='utf-8-sig', errors='replace')[-2500:])
            raise RuntimeError(f'Unexpected setup exit {proc.returncode} (expected {expect})')
        if not expect:
            assert b'Shopstudio extraction active - file path hidden' in log.read_bytes().replace(b'\0', b'')
            assert registration() == (target, VERSION)


def verify_install(target, expected, existing_browser=None):
    assert registration() == (target, VERSION)
    assert list(target.glob('unins*.exe')) == [target/'unins000.exe']
    assert any((target/'recht/Lizenzen').rglob('*'))
    assert not (target/'Uninstall-Test.exe').exists()
    assert not (DATA/'Nutzungsstatistik/Setup-v1.txt').exists()
    assert not (LOCAL/'Programs/InternetmarkeStudio/InternetmarkeStudio.exe').exists()
    # Check every shipped file. Only our test marker, prior browser and Inno's own
    # uninstall records are allowed beyond the immutable runtime.
    actual = manifest(target)
    extra = {name for name in actual if name.startswith('unins')}
    if existing_browser is not None:
        assert (target/'eigene-datei.txt').read_bytes() == b'Bestand'
        assert manifest(target/'pruefbrowser') == existing_browser
        extra |= {'eigene-datei.txt', *('pruefbrowser/'+n for n in existing_browser)}
    else:
        assert not (target/'pruefbrowser').exists()
    assert {k:v for k,v in actual.items() if k not in extra} == expected
    for cmd in ('ShopJtl.exe', 'ShopNewsletter.exe', 'ShopSales.exe'):
        assert (target/'jtl-bridge'/cmd).is_file()
    subprocess.run([str(target/'jtl-bridge/ShopSales.exe'), '--sales-smoke'], timeout=45, check=True)
    print('Alle', len(expected), 'Programmdateien geprüft', target, flush=True)


def smoke(target):
    with tempfile.TemporaryDirectory() as temp:
        log = Path(temp)/'smoke.txt'
        env = dict(os.environ, SHOPSTUDIO_SMOKE_LOG=str(log))
        p = subprocess.run([str(target/APP), '--smoke'], timeout=210, env=env)
        trace = log.read_text('utf-8-sig') if log.is_file() else ''
        print(trace[-5000:], flush=True)
        assert p.returncode == 0
        for line in ('Modellwechsel geprüft', 'Jahreswechsel, Bedienung und Kontingente',
                     'Nutzungsbedingungen vollständig angezeigt', 'Newsletter '+VERSION,
                     'Shopstudio '+VERSION, 'Support '+VERSION+' · Sidebar, Bild und Fallanzeige geprüft'):
            assert line in trace, line


def test():
    cfg = config()
    base = TMP/'ShopstudioBase'
    clean = LOCAL/'Programs'/'Heimatkraft Shopstudio'
    assert registration() == (base, OLD) and not clean.exists()
    assert not DATA.exists() or not list(DATA.rglob('*'))
    expected = manifest(DIST)
    assert len(expected) == 2291 and fingerprint(expected) == cfg['final_sha256']
    old_browser = TMP/f'Browser-{OLD}.zip'
    assert digest(old_browser) == OLD_BROWSER
    with zipfile.ZipFile(old_browser) as z:
        z.extractall(TMP/'Browser-Alt')
    shutil.move(TMP/'Browser-Alt'/'pruefbrowser', base/'pruefbrowser')
    preserved = manifest(base/'pruefbrowser')
    assert len(preserved) == 70 and 'firefox-1586/firefox/firefox.exe' in preserved
    (base/'eigene-datei.txt').write_bytes(b'Bestand')
    DATA.mkdir(exist_ok=True, parents=True)
    (DATA/'app.lock').write_bytes(b'0')
    (DATA/'Entwurf.test').write_bytes(b'Bestand')
    profile = manifest(DATA)
    with (DATA/'app.lock').open('r+b'):
        install(base, expect=7)
    assert registration() == (base, OLD) and manifest(DATA) == profile
    install(base)
    verify_install(base, expected, preserved)
    smoke(base)
    assert manifest(DATA) == profile
    assert (base/'eigene-datei.txt').read_bytes() == b'Bestand'
    assert manifest(base/'pruefbrowser') == preserved
    # Simultaneous installations into two folders are rejected by the new wizard.
    # Unregister the disposable previous test first, preserving its user data.
    install(clean, expect=7)
    assert not clean.exists()
    subprocess.run([str(base/'unins000.exe'), '/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART'],
                   timeout=120, check=True)
    deadline = time.monotonic()+80
    while registration() or (base/APP).exists() or (base/'unins000.exe').exists():
        assert time.monotonic() < deadline
        time.sleep(.25)
    assert (base/'eigene-datei.txt').read_bytes() == b'Bestand'
    assert manifest(base/'pruefbrowser') == preserved and manifest(DATA) == profile
    # Move only this known synthetic profile aside before the fresh install.
    DATA.rename(DATA.with_name('Shopstudio-Testprofil-404'))
    assert not DATA.exists()
    install(clean)
    verify_install(clean, expected)
    subprocess.run([sys.executable, str(ROOT/'compact380.py'), '--measure', str(clean)], check=True)
    smoke(clean)
    assert not (clean/'pruefbrowser').exists()
    with zipfile.ZipFile(OUT/ADDON) as z:
        z.extractall(clean)
    assert manifest(clean/'pruefbrowser') == preserved
    smoke(clean)
    size = (OUT/SETUP).stat().st_size
    assert 90_000_000 < size < 180_000_000
    with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as fp:
        for key, value in (('digest', digest(OUT/SETUP)), ('bytes', size),
                           ('addon_sha', digest(OUT/ADDON)), ('addon_bytes', (OUT/ADDON).stat().st_size)):
            print(key, value)
            print(f'{key}={value}', file=fp)


if __name__ == '__main__':
    test()
