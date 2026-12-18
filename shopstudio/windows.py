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
assert config['version']=='0.35.0'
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
with zipfile.ZipFile(io.BytesIO(read_asset(config['package']))) as archive:
    wanted={'Heimatkraft-Shopstudio.exe','jtl-bridge/ShopJtl.dll','_internal/README.md',
            'jtl-bridge/ShopJtl.exe','jtl-bridge/ShopJtl.deps.json','jtl-bridge/ShopJtl.runtimeconfig.json',
            '_internal/newsletter_customers.sql','_internal/newsletter_plugin.php','_internal/alt_plugin.php',
            'recht/Datenschutz.txt'}
    assert set(archive.namelist())==wanted and len(archive.namelist())==len(wanted)
    for name in sorted(wanted):
        assert (dist/name).is_file() or name=='_internal/alt_plugin.php'
        data=archive.read(name)
        if name.endswith(('.dll','.exe')):assert data[:2]==b'MZ'
        (dist/name).write_bytes(data)
        print(name,hashlib.sha256(data).hexdigest())
assert '0.35.0' in (dist/'_internal/README.md').read_text(encoding='utf-8').splitlines()[0]

# Trim only the staged runtime copy, never the existing installation.
bridge=dist/'jtl-bridge'
for locale in ('cs','es','fr','it','ja','ko','pl','pt-BR','ru','tr','zh-Hans','zh-Hant'):
    for path in (bridge/locale).glob('*.resources.dll'):
        path.unlink()
    if (bridge/locale).is_dir():
        (bridge/locale).rmdir()
for part in ('Core','WinForms','Wpf'):
    (bridge/('Microsoft.Web.WebView2.'+part+'.xml')).unlink(missing_ok=True)
shutil.copytree(dist/'recht','shopstudio/recht')

def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()

files={p.relative_to(dist).as_posix().casefold():digest(p) for p in dist.rglob('*') if p.is_file()}
files['beispiel.csv']=digest(Path('shopstudio/Beispiel.csv'))
assert len(files)==2351
manifest=json.dumps(sorted(files.items()),separators=(',',':'),ensure_ascii=True).encode()
actual=hashlib.sha256(manifest).hexdigest()
print('Shopstudio 0.35.0',len(files),'files',actual)
assert actual==config['distribution_sha256'], 'Unexpected runtime file or hash'
