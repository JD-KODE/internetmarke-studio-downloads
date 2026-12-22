"""Verify the exact tested bytes again before publishing the Windows release."""
import hashlib
import json
import os
from pathlib import Path
from publish import gh,wait_public,REPO

assert os.environ['GH_REPO']==REPO
info=json.loads(Path('shopstudio/windows.json').read_text(encoding='utf-8'))
assert info['version']=='0.37.1'
tag='shopstudio-v0.37.1'
exe=Path('out/Heimatkraft-Shopstudio-Setup-0.37.1.exe')
size=exe.stat().st_size
digest=hashlib.sha256(exe.read_bytes()).hexdigest()
assert digest==os.environ['SHA256'] and size==int(os.environ['SIZE'])
addon=Path('out/Heimatkraft-Shopstudio-Pruefbrowser-0.37.1.zip')
addon_size=addon.stat().st_size
addon_digest=hashlib.sha256(addon.read_bytes()).hexdigest()
assert addon_digest==os.environ['ADDON_SHA256'] and addon_size==int(os.environ['ADDON_SIZE'])
browser_sum=addon.with_suffix('.sha256')
browser_sum.write_text(addon_digest+'\n',encoding='ascii')
sums=exe.with_suffix('.sha256')
sums.write_text(digest+'\n',encoding='ascii')
notes=Path('out/notes.md')
notes.write_text(info['notes'],encoding='utf-8')
releases=json.loads(gh('release','list','--limit','1000','--json','tagName,isDraft'))
assert not any(r['tagName']==tag for r in releases), 'Version bereits vorhanden'
gh('release','create',tag,'--draft','--latest=false','--title','Heimatkraft Shopstudio 0.37.1','--notes-file',str(notes),str(exe),str(sums),str(addon),str(browser_sum),'--target',os.environ['GITHUB_SHA'])
release=json.loads(gh('release','view',tag,'--json','databaseId,isDraft'))
assert release['isDraft']
items=json.loads(gh('api',f"repos/{REPO}/releases/{int(release['databaseId'])}/assets"))
actual={a['name']:(a['size'],a['digest']) for a in items}
assert actual=={f.name:(f.stat().st_size,'sha256:'+hashlib.sha256(f.read_bytes()).hexdigest()) for f in (exe,sums,addon,browser_sum)}
gh('release','edit',tag,'--draft=false','--latest=false','--notes-file',str(notes))
wait_public(tag,exe.name,size,digest)
wait_public(tag,addon.name,addon_size,addon_digest)
