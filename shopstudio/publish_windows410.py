"""Publish only the audited 0.41.0 Windows assets and verify anonymous downloads."""
import json
import os
from pathlib import Path
from publish import gh, wait_public, REPO
from windows410 import VERSION, SETUP, ADDON, config, digest


def publish():
    cfg = config()
    assert os.environ['GH_REPO'] == REPO == 'JD-KODE/internetmarke-studio-downloads'
    assert VERSION == '0.41.0'
    tag = 'shopstudio-v' + VERSION
    out = Path('out')
    exe, browser = out/SETUP, out/ADDON
    assert {p.name for p in out.iterdir()} == {SETUP, ADDON}
    for path, key in [(exe, ''), (browser, 'ADDON_')]:
        assert path.is_file() and not path.is_symlink()
        assert path.stat().st_size == int(os.environ[key+'SIZE'])
        sha = digest(path)
        assert sha == os.environ[key+'SHA256']
        path.with_suffix('.sha256').write_bytes((sha+'\n').encode('ascii'))
    files = [exe, exe.with_suffix('.sha256'), browser, browser.with_suffix('.sha256')]
    notes = out/'notes.md'
    notes.write_text(cfg['notes'], encoding='utf-8')
    releases = json.loads(gh('release', 'list', '--limit', '1000', '--json', 'tagName,isDraft'))
    assert not any(r['tagName'] == tag for r in releases), 'Version bereits vorhanden'
    refs = json.loads(gh('api', f'repos/{REPO}/git/matching-refs/tags/{tag}'))
    assert not any(r['ref'] == 'refs/tags/'+tag for r in refs), 'Tag bereits vorhanden'
    gh('release', 'create', tag, '--draft', '--latest=false', '--title', 'Heimatkraft Shopstudio '+VERSION,
       '--notes-file', str(notes), '--target', os.environ['GITHUB_SHA'], *map(str, files))
    release = json.loads(gh('release', 'view', tag, '--json', 'databaseId,isDraft,tagName,isPrerelease'))
    assert release['isDraft'] and not release['isPrerelease'] and release['tagName'] == tag
    items = json.loads(gh('api', f"repos/{REPO}/releases/{int(release['databaseId'])}/assets"))
    assert len(items) == len(files) and all(a['state'] == 'uploaded' for a in items)
    actual = {a['name']: (a['size'], a['digest']) for a in items}
    assert actual == {f.name: (f.stat().st_size, 'sha256:'+digest(f)) for f in files}
    gh('release', 'edit', tag, '--draft=false', '--latest=false', '--notes-file', str(notes))
    for f in (exe, browser):
        wait_public(tag, f.name, f.stat().st_size, digest(f))


if __name__ == '__main__':
    publish()
