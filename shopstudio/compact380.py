"""Generate Inno run entries only for specific immutable payload files.
No wildcard or directory traversal on the customer's machine. NTFS LZX
compression is optional on systems which don't support compact.exe.
"""
from pathlib import Path
import ctypes
import sys


def entries(files):
    names=[]
    length=0
    for name in sorted(files):
        if any(c in name for c in ('*','?','"','{','}','\r','\n',':',';')) or '..' in Path(name).parts:
            raise ValueError('Unexpected filename in build manifest')
        # All runtime files are referenced relative to Inno's {app} working directory.
        escaped='""'+name+'""'
        if length+len(escaped)>3200 and names:
            yield ' '.join(names)
            names=[]
            length=0
        names.append(escaped)
        length+=1+len(escaped)
    if names:
        yield ' '.join(names)


def generate():
    root=Path('dist/Heimatkraft-Shopstudio')
    assert (root/'Heimatkraft-Shopstudio.exe').is_file()
    files=[str(f.relative_to(root)) for f in root.rglob('*') if f.is_file() and f.stat().st_size>8192]
    assert len(files)>50
    with Path('output/compact380.iss').open('w',encoding='utf-8-sig') as dst:
        for group in entries(files):
            print('Filename: "{sys}\\compact.exe"; Parameters: "/C /EXE:LZX /A /I /Q '+group+
                  '"; WorkingDir: "{app}"; StatusMsg: "Shopstudio platzsparend installieren …"; '
                  'Flags: runhidden waituntilterminated skipifdoesntexist',file=dst)
    print('NTFS file manifest',len(files))


def measure():
    root=Path(sys.argv[2])
    files=[f for f in root.rglob('*') if f.is_file()]
    assert len(files)>100 and (root/'Heimatkraft-Shopstudio.exe').exists()
    get=ctypes.windll.kernel32.GetCompressedFileSizeW
    get.argtypes=(ctypes.c_wchar_p,ctypes.c_void_p)
    get.restype=ctypes.c_uint32
    sizes=[get(str(f),None) for f in files]
    assert max(sizes)<0xffffffff
    allocated=sum((size+4095)//4096*4096 for size in sizes)
    print('NTFS380',len(files),sum(f.stat().st_size for f in files),sum(sizes),allocated)
    assert allocated<180000000,'Windows-Installation überschreitet das Ziel von 180 MB'


if __name__=='__main__':
    (measure if '--measure' in sys.argv else generate)()
