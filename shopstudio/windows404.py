"""Reproduce the audited Shopstudio 0.40.4 payload on the Windows release runner."""
from pathlib import Path
import base64
import hashlib
import json
import os
import shutil
import subprocess
import zipfile


REPO = 'JD-KODE/internetmarke-studio-downloads'
VERSION = '0.40.4'
OLD = '0.39.1'
ROOT = Path('shopstudio')
DIST = ROOT/'dist'/'Heimatkraft-Shopstudio'
OUT = ROOT/'output'
CONFIG = ROOT/'updates'/f'{VERSION}.json'
SETUP = f'Heimatkraft-Shopstudio-Setup-{VERSION}.exe'
ADDON = f'Heimatkraft-Shopstudio-Pruefbrowser-{VERSION}.zip'
APP = 'Heimatkraft-Shopstudio.exe'
BASE_EXE = '51d6647967e3a45d023922007b147d8a6e244a674849d5f158e7f52369128a4e'
OLD_BROWSER = 'c03b8a84d826a6399f20b9cc0559bf03389d7cc395f57bfb1f74e36fdefe95f1'
NEW_FILES = {'_internal/sales.sql', *('jtl-bridge/ShopSales.' + suffix
             for suffix in ('exe', 'dll', 'deps.json', 'runtimeconfig.json'))}


def config():
    if (os.environ['GITHUB_REPOSITORY'] != REPO or os.environ['GITHUB_REF'] != 'refs/heads/main'
            or os.environ['GITHUB_EVENT_NAME'] != 'push' or not __debug__):
        raise RuntimeError('Unexpected release context')
    data = json.loads(CONFIG.read_text(encoding='utf-8'))
    assert data['version'] == VERSION and data['notes'].strip()
    return data


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def manifest(root):
    result = {}
    for p in root.rglob('*'):
        if p.is_file():
            key = p.relative_to(root).as_posix().casefold()
            assert key not in result and not p.is_symlink()
            result[key] = digest(p)
    return result


def fingerprint(files):
    data = json.dumps(sorted(files.items()), separators=(',', ':'), ensure_ascii=True).encode()
    return hashlib.sha256(data).hexdigest()


def wizard_assets():
    # Match the artwork used on the private runner, with the same relative paths.
    (ROOT/'installer').mkdir()
    for name, blob in [('shopstudio-setup.png', '6405b3872e8d3ad0c47335de66501942251601e2'),
                       ('versandstudio.bmp', 'f689bc475b46e143ffabf1d3114b853e0f990943')]:
        src = ROOT/name
        assert subprocess.check_output(['git', 'hash-object', str(src)], text=True).strip() == blob
        shutil.copy2(src, ROOT/'installer'/name)
    blob = 'c8c22c1db273c19f5ed064d8c0fbbc556f2cd34f'
    result = json.loads(subprocess.check_output(['gh', 'api', 'repos/'+REPO+'/git/blobs/'+blob]))
    assert result['sha'] == blob and result['encoding'] == 'base64' and 0 < result['size'] <= 2097152
    icon = base64.b64decode(result['content'])
    assert hashlib.sha256(icon).hexdigest() == '64ce3855d96791001fe200f55de774aa09fa2d50303dece70a98137386a97712'
    (ROOT/'assets').mkdir()
    (ROOT/'assets'/'shopstudio.ico').write_bytes(icon)


def rebuild(archive, previous):
    assert hashlib.sha256(previous).hexdigest() == BASE_EXE
    inputs = (previous, archive.read('update.bin'))
    pieces = json.loads(archive.read('offsets.json'))
    assert isinstance(pieces, list) and 0 < len(pieces) <= 10000
    app = bytearray()
    for source_id, start, size in pieces:
        assert all(type(i) is int for i in (source_id, start, size))
        assert source_id in (0, 1) and 0 <= start < start+size <= len(inputs[source_id])
        assert len(app)+size <= 32_000_000
        app.extend(inputs[source_id][start:start+size])
    assert app[:2] == b'MZ'
    return bytes(app)


def payload(source, cfg):
    assert (source/'recht/Nutzungsbedingungen.txt').is_file()
    DIST.mkdir(parents=True, exist_ok=False)
    for p in source.iterdir():
        if p.name.startswith('unins'):
            continue
        if p.is_dir():
            shutil.copytree(p, DIST/p.name)
        else:
            shutil.copy2(p, DIST/p.name)
    expected = manifest(DIST)
    assert len(expected) == 2286 and fingerprint(expected) == cfg['base_sha256']
    print('Verified prior install', len(expected), cfg['base_sha256'])
    update_path = ROOT/'updates'/f'{VERSION}.zip'
    package = cfg['package']
    assert (package['path'] == update_path.as_posix() and not update_path.is_symlink()
            and 0 < update_path.stat().st_size == package['size'] <= 16_000_000
            and digest(update_path) == package['sha256'])
    wanted = {APP, '_internal/README.md', 'recht/Datenschutz.txt', *NEW_FILES}
    if 'recht/Nutzungsbedingungen.txt' in cfg['updated_sha256']:
        wanted.add('recht/Nutzungsbedingungen.txt')
    assert set(cfg['updated_sha256']) == wanted
    with zipfile.ZipFile(update_path) as archive:
        contents = (wanted-{APP}) | {'offsets.json', 'update.bin'}
        assert set(archive.namelist()) == contents and len(archive.namelist()) == len(contents)
        assert sum(entry.file_size for entry in archive.infolist()) <= 32_000_000
        assert archive.testzip() is None
        for name in sorted(wanted):
            target = DIST/name
            assert target.is_file() == (name not in NEW_FILES)
            data = rebuild(archive, target.read_bytes()) if name == APP else archive.read(name)
            sha = hashlib.sha256(data).hexdigest()
            assert sha == cfg['updated_sha256'][name], name
            expected[name.casefold()] = sha
            target.parent.mkdir(exist_ok=True)
            target.write_bytes(data)
            print(name, sha)
    for name in ('_internal/README.md', 'recht/Datenschutz.txt'):
        body = (DIST/name).read_text('utf-8-sig')
        assert VERSION in body and 'Private Vollversion' not in body
    assert not (DIST/'pruefbrowser').exists()
    actual = manifest(DIST)
    assert actual == expected and len(actual) == 2291
    assert fingerprint(actual) == cfg['final_sha256']
    print('Verified complete runtime', len(actual), cfg['final_sha256'])


def browser_package(prior):
    assert digest(prior) == OLD_BROWSER
    guide = 'Zuerst-lesen-Pruefbrowser.txt'
    addon = OUT/ADDON
    OUT.mkdir(exist_ok=True)
    with zipfile.ZipFile(prior) as original:
        names = original.namelist()
        assert len(set(names)) == len(names) and guide in names
        assert all(n == guide or n.startswith(('pruefbrowser/', 'Pruefbrowser-Hinweise/')) for n in names)
        assert all('..' not in n.split('/') and chr(92) not in n and ':' not in n for n in names)
        assert sum(n.startswith('pruefbrowser/') for n in names) == 70
        assert 'pruefbrowser/firefox-1586/firefox/firefox.exe' in names
        hints = original.read(guide).decode('utf-8-sig')
        assert hints.startswith('Heimatkraft Shopstudio '+OLD)
        hints = hints.replace('Heimatkraft Shopstudio '+OLD, 'Heimatkraft Shopstudio '+VERSION, 1)
        preserved = {}
        with zipfile.ZipFile(addon, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=7) as package:
            for name in names:
                data = hints.encode('utf-8-sig') if name == guide else original.read(name)
                preserved[name] = hashlib.sha256(data).hexdigest()
                package.writestr(name, data)
    with zipfile.ZipFile(addon) as package:
        assert package.namelist() == names
        assert all(hashlib.sha256(package.read(n)).hexdigest() == preserved[n] for n in names)
    print(addon.name, addon.stat().st_size, digest(addon))


if __name__ == '__main__':
    settings = config()
    temp = Path(os.environ['RUNNER_TEMP'])
    wizard_assets()
    payload(temp/'ShopstudioBase', settings)
    browser_package(temp/f'Browser-{OLD}.zip')
