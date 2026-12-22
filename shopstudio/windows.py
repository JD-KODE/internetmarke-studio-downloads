"""Rebuild the public Windows setup from its pinned distribution and compiled release files."""
import base64
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import zipfile
import io
import os

repo = 'JD-KODE/internetmarke-studio-downloads'
assert os.environ['GITHUB_REPOSITORY']==repo
config=json.loads(Path('shopstudio/windows.json').read_text(encoding='utf-8'))
assert config['version']=='0.37.1'
source=Path(os.environ['RUNNER_TEMP'])/'ShopstudioBase'
source.mkdir(exist_ok=True)
dist=Path('shopstudio/dist/Heimatkraft-Shopstudio')
dist.mkdir(parents=True,exist_ok=False)
assert (source/'recht/Nutzungsbedingungen.txt').is_file()
for p in source.iterdir():
    if p.name.startswith('unins') or p.name=='Beispiel.csv':continue
    if p.is_dir():shutil.copytree(p,dist/p.name)
    else:shutil.copy2(p,dist/p.name)
shutil.copy2(source/'Beispiel.csv','shopstudio')
(dist/'jtl-bridge/ShopJtl.pdb').unlink(missing_ok=True)

def read_asset(entry):
    output=bytearray()
    for part in entry['blobs']:
        assert len(part)==40 and all(c in 'abcdef0123456789' for c in part)
        result=json.loads(subprocess.check_output(['gh','api','repos/'+repo+'/git/blobs/'+part]))
        assert result['sha']==part and result['encoding']=='base64' and result['size']<=2097152
        output.extend(base64.b64decode(result['content']))
    assert hashlib.sha256(output).hexdigest()==entry['sha256']
    return bytes(output)

Path('shopstudio/assets').mkdir()
Path('shopstudio/assets/shopstudio.ico').write_bytes(read_asset(config['icon']))
def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def manifest():
    files={p.relative_to(dist).as_posix().casefold():digest(p) for p in dist.rglob('*') if p.is_file()}
    files['beispiel.csv']=digest(Path('shopstudio/Beispiel.csv'))
    return files


def fingerprint(files):
    data=json.dumps(sorted(files.items()),separators=(',',':'),ensure_ascii=True).encode()
    return len(files),hashlib.sha256(data).hexdigest()


expected=manifest()
baseline=fingerprint(expected)
print('Shopstudio 0.36.3', baseline)
assert baseline==(2355,config['base_sha256']), 'Unexpected prior installation'
# The compiled changes are tracked alongside this manifest for reproducible builds.
package_info = config['package']
update_path = Path('shopstudio/updates/0.37.1.zip')
if (package_info['path'] != update_path.as_posix() or update_path.is_symlink()
        or update_path.stat().st_size != package_info['size'] or package_info['size'] != 850399):
    raise ValueError('Unerwartete Update-Datei')
compiled_update = update_path.read_bytes()
if hashlib.sha256(compiled_update).hexdigest() != package_info['sha256']:
    raise ValueError('Prüfsumme des kompilierten Updates stimmt nicht')
with zipfile.ZipFile(io.BytesIO(compiled_update)) as archive:
    wanted={'Heimatkraft-Shopstudio.exe','_internal/README.md','recht/Datenschutz.txt','recht/Komponenten.txt','recht/Drittanbieter.txt'}
    exe='Heimatkraft-Shopstudio.exe'
    contents=(wanted-{exe})|{'offsets.json','update.bin'}
    assert set(archive.namelist())==contents and len(archive.namelist())==len(contents)
    assert set(config['updated_sha256'])==wanted
    for name in sorted(wanted):
        assert (dist/name).is_file()
        if name==exe:
            # Reuse only byte ranges of the verified predecessor. Verify the complete
            # reconstructed application below before writing it to the staging area.
            inputs=((dist/exe).read_bytes(),archive.read('update.bin'))
            pieces=json.loads(archive.read('offsets.json'))
            assert len(pieces)<=10000
            app=bytearray()
            for source_id,start,size in pieces:
                assert source_id in (0,1) and 0<=start<start+size<=len(inputs[source_id])
                assert len(app)+size<=16000000
                app.extend(inputs[source_id][start:start+size])
            data=bytes(app)
        else:
            data=archive.read(name)
        if name.endswith(('.dll','.exe')):assert data[:2]==b'MZ'
        wanted_hash=config['updated_sha256'][name]
        assert name.casefold() in expected and hashlib.sha256(data).hexdigest()==wanted_hash
        expected[name.casefold()]=wanted_hash
        (dist/name).write_bytes(data)
        print(name,hashlib.sha256(data).hexdigest())
assert '0.37.1' in (dist/'_internal/README.md').read_text(encoding='utf-8').splitlines()[0]
# Package the unchanged, verified buyer-test browser separately. Only touch staging.
browser=dist/'pruefbrowser'
assert (browser/'firefox-1586/firefox/firefox.exe').is_file()
separate={key for key in expected if key.startswith('pruefbrowser/')}
assert len(separate)==70
addon=Path('shopstudio/output/Heimatkraft-Shopstudio-Pruefbrowser-0.37.1.zip')
addon.parent.mkdir(exist_ok=True)
hints="""Heimatkraft Shopstudio 0.37.1 · Optionaler Prüfbrowser

Dieses Paket wird nur für den Käufertest benötigt, wenn Edge und Chrome nicht starten.
Für die Anmeldung an der Shopverwaltung verwendet Shopstudio weiterhin Microsoft WebView2.

1. Shopstudio schließen und diese ZIP vollständig in einen leeren Ordner entpacken.
2. Den Ordner pruefbrowser neben Heimatkraft-Shopstudio.exe kopieren.
   Bei der Standardinstallation liegt die Datei unter
   %LOCALAPPDATA%\\Programs\\Heimatkraft Shopstudio.
   Einen vorhandenen Prüfbrowser kannst du weiterverwenden. Vorhandene Dateien nicht mischen.
3. Shopstudio öffnen und den Käufertest erneut starten. Der Browser startet automatisch
   mit einem eigenen temporären Profil. Eine Installation von Firefox ist nicht erforderlich.

Die Dateien stammen aus der öffentlichen Version 0.36.3. Lizenzhinweise und Verweise
auf die Quelltexte stehen unter Pruefbrowser-Hinweise. Firefox enthält auch about:license.
"""
with zipfile.ZipFile(addon,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as package:
    package.writestr('Zuerst-lesen-Pruefbrowser.txt',hints.encode('utf-8-sig'))
    for src in sorted(browser.rglob('*')):
        if src.is_file():package.write(src,src.relative_to(dist).as_posix())
    for src in sorted((dist/'recht').rglob('*')):
        if src.is_file() and ('Lizenzen' in src.parts or src.name in ('Drittanbieter.txt','Komponenten.txt')):
            package.write(src,'Pruefbrowser-Hinweise/'+src.relative_to(dist).as_posix())
with zipfile.ZipFile(addon) as package:
    assert package.testzip() is None
    archived={name.casefold():hashlib.sha256(package.read(name)).hexdigest() for name in package.namelist()
              if name.startswith('pruefbrowser/')}
    assert archived=={key:expected[key] for key in separate}
shutil.rmtree(browser)
for key in separate:del expected[key]
print(addon.name,addon.stat().st_size,digest(addon))
shutil.copytree(dist/'recht','shopstudio/recht')
verified=manifest()
count,actual=fingerprint(verified)
print('Shopstudio 0.37.1',count,'files',actual)
assert count==2285 and verified==expected, 'Unexpected runtime file or hash'
