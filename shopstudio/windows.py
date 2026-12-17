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
assert config['version']=='0.31.0'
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
shutil.copytree(source/'recht','shopstudio/recht')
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
            '_internal/newsletter_customers.sql','_internal/newsletter_plugin.php'}
    assert set(archive.namelist())==wanted and len(archive.namelist())==len(wanted)
    for name in sorted(wanted):
        assert (dist/name).is_file()
        data=archive.read(name)
        if name.endswith(('.dll','.exe')):assert data[:2]==b'MZ'
        (dist/name).write_bytes(data)
        print(name,hashlib.sha256(data).hexdigest())
assert '0.31.0' in (dist/'_internal/README.md').read_text(encoding='utf-8').splitlines()[0]
