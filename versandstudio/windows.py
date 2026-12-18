"""Assemble and verify the Windows update from public, hash-pinned distribution files."""
import base64
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import urllib.request
import zipfile

REPO = 'JD-KODE/internetmarke-studio-downloads'
VERSION = '1.0.19'
APP = 'InternetmarkeStudio.exe'
TARGET = Path(os.environ['RUNNER_TEMP']) / 'Versandstudio'
BASE = 'https://github.com/' + REPO + '/releases/download/'
SETUP = Path('output') / f'Heimatkraft-Versandstudio-Setup-{VERSION}.exe'
CFG = json.loads(Path('windows.json').read_text(encoding='utf-8'))
assert sys.platform == 'win32' and os.environ['GITHUB_REPOSITORY'] == REPO
assert CFG['version'] == VERSION and __debug__ and os.environ.get('GITHUB_ACTIONS') == 'true'


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def install(exe, path):
    return subprocess.run([str(exe.resolve()), '/VERYSILENT', '/SUPPRESSMSGBOXES',
                           '/NORESTART', '/DIR=' + str(path)], timeout=150).returncode


def prepare():
    old = Path('previous.exe')
    urllib.request.urlretrieve(BASE + 'v1.0.18/Heimatkraft-Versandstudio-Setup-1.0.18.exe', old)
    assert digest(old) == '0ad76524e41d976f6a6d4183ce155ad5bfea4c2038d5cfdaaf591f471b1dc7b8'
    assert not TARGET.exists() and install(old, TARGET) == 0
    assert digest(TARGET / APP) == 'e231886c8c53cdee35ca783887a1d113e1f2ce8372b7988b56b1e3665da1b6f8'
    dist = Path('dist/InternetmarkeStudio')
    dist.mkdir(parents=True)
    for folder in ('_internal', 'jtl-bridge'):
        shutil.copytree(TARGET / folder, dist / folder)
    shutil.copytree(TARGET / 'recht', 'recht')
    Path('app/assets').mkdir(parents=True)
    for name in ('Beispiel-JTL.csv', 'Wawi-Import-Anleitung.txt'):
        shutil.copy2(TARGET / name, Path('app') / name)
    bundle = bytearray()
    for part in CFG['blobs']:
        assert re.fullmatch('[a-f0-9]{40}', part)
        result = json.loads(subprocess.check_output(['gh', 'api', f'repos/{REPO}/git/blobs/{part}']))
        assert result['sha'] == part and result['encoding'] == 'base64' and result['size'] <= 2097152
        bundle.extend(base64.b64decode(result['content']))
    assert hashlib.sha256(bundle).hexdigest() == CFG['sha256']
    wanted = {APP, 'recht/Nutzungsbedingungen.txt', 'recht/Datenschutz.txt',
              'RELEASE-NOTES.txt', 'app/assets/studio-icon.ico'}
    with zipfile.ZipFile(io.BytesIO(bundle)) as archive:
        assert set(archive.namelist()) == set(CFG['files']) == wanted and len(archive.infolist()) == len(wanted)
        for name in sorted(wanted):
            out = dist / APP if name == APP else Path(name)
            out.write_bytes(archive.read(name))
            assert digest(out) == CFG['files'][name]
    print('Öffentliche Basis 1.0.18 und alle aktualisierten Dateien geprüft.')


def smoke(path, provider=''):
    report = TARGET.parent / ('check-' + (provider or 'all') + '.json')
    report.unlink(missing_ok=True)
    result = subprocess.run([str(path / APP), '--self-test', str(report)], timeout=120,
                            env=dict(os.environ, STUDIO_TEST_PROVIDER=provider))
    assert report.is_file(), f'Kein Ergebnis für {provider}, Exitcode {result.returncode}'
    data = json.loads(report.read_text(encoding='utf-8'))
    assert result.returncode == 0 and data['ok'] is True, data
    if provider:
        assert data['provider'] == provider
    else:
        assert data['version'] == VERSION and data['purchase'] == 'not performed'
    print('Start und Funktion geprüft', path.name, provider or 'alle', flush=True)


def test():
    assert 45_000_000 < SETUP.stat().st_size < 150 * 1024 * 1024
    journal = Path(os.environ['LOCALAPPDATA']) / 'MyBeltInternetmarkeDirekt'
    journal.mkdir(exist_ok=True)
    lock = journal / 'app.lock'
    request = journal / 'update-exit.request'
    blocked = TARGET.parent / 'Blocked'
    assert not blocked.exists() and not request.exists()
    with lock.open('xb') as handle:
        assert install(SETUP, blocked) != 0 and request.is_file()
        assert not (blocked / APP).exists()
    lock.unlink()
    request.unlink()
    print('Schutz bei laufendem Versandstudio geprüft.', flush=True)
    marker = TARGET / 'bestand.txt'
    marker.write_text('Bestand', encoding='utf-8')
    for folder in (TARGET, TARGET.parent / 'Versandstudio Neu'):
        assert (folder / APP).exists() == (folder == TARGET)
        assert install(SETUP, folder) == 0
        for name in [APP, 'recht/Datenschutz.txt', 'recht/Nutzungsbedingungen.txt', 'RELEASE-NOTES.txt']:
            installed = 'Versandstudio-Hinweise.txt' if name == 'RELEASE-NOTES.txt' else name
            assert digest(folder / installed) == CFG['files'][name], name
        assert marker.read_text(encoding='utf-8') == 'Bestand'
        smoke(folder)
        if folder != TARGET:
            for provider in ('dhl', 'post', 'empty'):
                smoke(folder, provider)
        subprocess.run([str(folder / 'unins000.exe'), '/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART'],
                       check=True, timeout=120)
        assert not (folder / APP).exists() and marker.read_text(encoding='utf-8') == 'Bestand'
        print('Installation, Programmstart und Deinstallation erfolgreich', folder.name)
    shop = TARGET.parent / 'Shopstudio.exe'
    urllib.request.urlretrieve(BASE + 'shopstudio-v0.31.0/Heimatkraft-Shopstudio-Setup-0.31.0.exe', shop)
    assert shop.stat().st_size == 214041665
    assert digest(shop) == 'a66ed43ecf0e2db56668ef044bf936ffae7cdcb102080cf30cc45a24f938afc2'
    print('Optionaler Shopstudio-Download geprüft, keine Zusatzinstallation.')
    checksum = digest(SETUP)
    print(SETUP.name, SETUP.stat().st_size, checksum)
    shutil.copy2('RELEASE-NOTES.txt', SETUP.parent)
    with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as output:
        print('digest=' + checksum, file=output)
        print('bytes=' + str(SETUP.stat().st_size), file=output)


if __name__ == '__main__':
    {'prepare': prepare, 'test': test}[sys.argv[1]]()
