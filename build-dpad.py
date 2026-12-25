import hashlib,struct,subprocess,tempfile,sys
from pathlib import Path
press,release=map(int,sys.argv[1:3])
assert 0 < release < press <= 32767
src=Path('squashfs-root/usr/lib/libSDL3.so.0').read_bytes()
assert hashlib.sha256(src).hexdigest()=='531468cec28a3f38feafa740bd09382fcdbfd9fff3524a4016c8e8927f8d5a3c'
with tempfile.TemporaryDirectory() as d:
    subprocess.run(['as','--defsym',f'PRESS={press}','--defsym',f'RELEASE={release}','dpad.S','-o',d+'/p.o'],check=True)
    subprocess.run(['objcopy','-O','binary','-j','.text',d+'/p.o',d+'/p'],check=True)
    code=Path(d+'/p').read_bytes()
site,stub=0x1e03b2,0x21c200
def jump(a,b): return b'\xe9'+struct.pack('<i',b-a-5)
assert src[site:site+5]==code[-5:]==bytes.fromhex('4839442428')
patch=code+jump(stub+len(code),site+5)
end=stub+len(patch)
assert end<0x21d000 and not any(src[stub:end])
out=bytearray(src)
def edit(at,old,new):
    old,new=bytes.fromhex(old),bytes.fromhex(new)
    assert len(old)==len(new) and src[at:at+len(old)]==old
    out[at:at+len(old)]=new
# Register only one pad. Force the left touch path inactive, send right as pad 0.
edit(0x1e007a,'e8 d1 73 eb ff','90 90 90 90 90')
edit(0x1e07e3,'41 83 e0 01','45 31 c0 90')
edit(0x1e08cf,'ba 01 00 00 00','ba 00 00 00 00')
out[stub:end]=patch
out[site:site+5]=jump(site,stub)
ph=64+2*56
assert struct.unpack_from('<IIQ',src,ph)==(1,5,0x38000)
assert struct.unpack_from('<QQ',src,ph+32)==(0x1e41d1,)*2
struct.pack_into('<QQ',out,ph+32,*([end-0x38000]*2))
dest=Path(sys.argv[3])
dest.mkdir(exist_ok=True)
with (dest/'libSDL3.so.0').open('xb') as f: f.write(out)
