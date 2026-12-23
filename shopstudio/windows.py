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
assert config['version']=='0.37.2'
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
print('Shopstudio 0.37.1', baseline)
assert config['base_sha256']=='5e7619c739bb1b376a366d3e8662208a87d7a8c7ce5a6d8d069b747c37ca69f0'
assert baseline==(2285,config['base_sha256']), 'Unexpected prior installation'
# The compiled changes are tracked alongside this manifest for reproducible builds.
package_info = config['package']
update_path = Path('shopstudio/updates/0.37.2.zip')
if (package_info['path'] != update_path.as_posix() or update_path.is_symlink()
        or update_path.stat().st_size != package_info['size'] or not 0 < package_info['size'] <= 16000000):
    raise ValueError('Unerwartete Update-Datei')
compiled_update = update_path.read_bytes()
if hashlib.sha256(compiled_update).hexdigest() != package_info['sha256']:
    raise ValueError('Prüfsumme des kompilierten Updates stimmt nicht')
with zipfile.ZipFile(io.BytesIO(compiled_update)) as archive:
    exe='Heimatkraft-Shopstudio.exe'
    companion='jtl-bridge/ShopNewsletter.'
    wanted={exe,'_internal/README.md'}|{companion+ext for ext in ('exe','dll','deps.json','runtimeconfig.json')}
    contents=(wanted-{exe})|{'offsets.json','update.bin'}
    assert set(archive.namelist())==contents and len(archive.namelist())==len(contents)
    assert set(config['updated_sha256'])==wanted
    assert sum(entry.file_size for entry in archive.infolist())<=32000000
    assert archive.testzip() is None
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
        if name.endswith('.json'):assert isinstance(json.loads(data.decode('utf-8-sig')),dict)
        wanted_hash=config['updated_sha256'][name]
        assert name.casefold() in expected and hashlib.sha256(data).hexdigest()==wanted_hash
        expected[name.casefold()]=wanted_hash
        (dist/name).write_bytes(data)
        print(name,hashlib.sha256(data).hexdigest())
assert '0.37.2' in (dist/'_internal/README.md').read_text(encoding='utf-8-sig').splitlines()[0]
# 0.37.1 already separated the browser. The workflow pins its public ZIP
# before this step. Keep all files and licence notices and update only the guide.
assert not (dist/'pruefbrowser').exists()
prior=Path(os.environ['RUNNER_TEMP'])/'Browser-0.37.1.zip'
addon=Path('shopstudio/output/Heimatkraft-Shopstudio-Pruefbrowser-0.37.2.zip')
addon.parent.mkdir(exist_ok=True)
guide='Zuerst-lesen-Pruefbrowser.txt'
browser_prefix='pruefbrowser/'
with zipfile.ZipFile(prior) as original:
    names=original.namelist()
    assert len(set(names))==len(names) and guide in names
    assert all(n==guide or n.startswith((browser_prefix,'Pruefbrowser-Hinweise/')) for n in names)
    assert all('..' not in n.split('/') and chr(92) not in n and ':' not in n for n in names)
    assert sum(n.startswith(browser_prefix) for n in names)==70
    assert 'pruefbrowser/firefox-1586/firefox/firefox.exe' in names
    hints=original.read(guide).decode('utf-8-sig')
    assert hints.startswith('Heimatkraft Shopstudio 0.37.1')
    hints=hints.replace('Heimatkraft Shopstudio 0.37.1','Heimatkraft Shopstudio 0.37.2',1)
    preserved={}
    with zipfile.ZipFile(addon,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as package:
        for name in names:
            data=hints.encode('utf-8-sig') if name==guide else original.read(name)
            preserved[name]=hashlib.sha256(data).hexdigest()
            package.writestr(name,data)
with zipfile.ZipFile(addon) as package:
    assert package.namelist()==names
    assert all(hashlib.sha256(package.read(n)).hexdigest()==preserved[n] for n in names)
print(addon.name,addon.stat().st_size,digest(addon))
shutil.copytree(dist/'recht','shopstudio/recht')
verified=manifest()
count,actual=fingerprint(verified)
print('Shopstudio 0.37.2',count,'files',actual)
assert count==2285 and verified==expected, 'Unexpected runtime file or hash'
