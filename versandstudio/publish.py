"""Release only the tested Windows artifact and verify both public update URLs."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import time
import urllib.request

repo = 'JD-KODE/internetmarke-studio-downloads'
version = '1.0.22'
tag = 'v' + version
assert __debug__ and os.environ['GH_REPO'] == repo
cfg = json.loads(Path('versandstudio/windows.json').read_text(encoding='utf-8'))
assert cfg['version'] == version
out = Path('out')
app = out / f'Heimatkraft-Versandstudio-Setup-{version}.exe'
old_name = out / f'Internetmarke-Studio-Setup-{version}.exe'
notes = out / 'RELEASE-NOTES.txt'
sums = out / 'SHA256.txt'


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def gh(*args):
    return subprocess.check_output(['gh', *map(str, args)], text=True)


def check_public(path):
    for attempt in range(10):
        try:
            url = f'https://github.com/{repo}/releases/download/{tag}/{path.name}'
            with urllib.request.urlopen(url, timeout=70) as stream:
                assert stream.status == 200 and stream.geturl().startswith('https://')
                actual = hashlib.sha256()
                count = 0
                while data := stream.read(1024 * 512):
                    count += len(data)
                    assert count <= path.stat().st_size
                    actual.update(data)
                assert count == path.stat().st_size and actual.hexdigest() == digest(path)
            print('Öffentlich verifiziert', path.name, count, actual.hexdigest(), flush=True)
            return
        except OSError:
            if attempt == 9:
                raise
            time.sleep(6)


assert digest(notes) == cfg['files']['RELEASE-NOTES.txt']
sha = digest(app)
assert sha == os.environ['SHA256'] and app.stat().st_size == int(os.environ['SIZE'])
shutil.copyfile(app, old_name)
sums.write_text(''.join(f'{sha}  {p.name}\n' for p in (app, old_name)), encoding='ascii')
files = [app, old_name, sums]
expected = {p.name: (p.stat().st_size, 'sha256:' + digest(p)) for p in files}
prior = json.loads(gh('api', f'repos/{repo}/releases/latest'))
assert prior['tag_name'] == 'v1.0.21', 'Neuere oder unerwartete Version gefunden'
releases = json.loads(gh('release', 'list', '--limit', '1000', '--json', 'tagName,isDraft'))
assert not any(item['tagName'] == tag for item in releases), 'Version bereits vorhanden'
gh('release', 'create', tag, '--draft', '--latest=false', '--title',
   'Heimatkraft Versandstudio ' + version, '--notes-file', notes, *files)
draft = json.loads(gh('release', 'view', tag, '--json', 'databaseId,isDraft'))
assert draft['isDraft']
items = json.loads(gh('api', f"repos/{repo}/releases/{int(draft['databaseId'])}/assets"))
assert len(items) == 3 and {a['name']: (a['size'], a['digest']) for a in items} == expected
assert json.loads(gh('api', f'repos/{repo}/releases/latest'))['tag_name'] == 'v1.0.21'
gh('release', 'edit', tag, '--draft=false', '--latest', '--notes-file', notes)
for p in files:
    check_public(p)
for _ in range(15):
    latest = json.loads(gh('api', f'repos/{repo}/releases/latest'))
    if latest['tag_name'] == tag and not latest['draft'] and not latest['prerelease']:
        assert {a['name']: (a['size'], a['digest']) for a in latest['assets']} == expected
        print('Aktuelles Versandstudio-Update', tag, sha)
        break
    time.sleep(5)
else:
    raise RuntimeError('Updatekanal noch nicht bestätigt')
