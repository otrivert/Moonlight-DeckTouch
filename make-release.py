from pathlib import Path
import hashlib,subprocess as sp,struct,tempfile
src=Path('squashfs-root/usr/bin/moonlight').read_bytes()
assert hashlib.sha256(src).hexdigest()=='a8c017f1f4e380fb78f7cac64475b56173697fedb51263eec5ca4888414e9c85'
base=0x1e7900
with tempfile.TemporaryDirectory() as d:
 sp.run(['as','release.S','-o',d+'/a.o'],check=True)
 sp.run(['ld','-Ttext',hex(base),'-e','arrival','--defsym=original_arrival=0x1e4270','--defsym=original_touch=0xbd790','--defsym=vendor=0x463b0','--defsym=product=0x46ef0',d+'/a.o','-o',d+'/a'],check=True)
 sp.run(['objcopy','-j','.text','-O','binary',d+'/a',d+'/raw'],check=True)
 code=Path(d+'/raw').read_bytes()
 sym={l.split()[2]:int(l.split()[0],16) for l in sp.check_output(['nm',d+'/a'],text=True).splitlines() if len(l.split())==3}
out=bytearray(src)
end=base+len(code)
assert end<0x1e8000 and not any(src[base:end])
out[base:end]=code
ph=64+56*3
assert struct.unpack_from('<IIQ',src,ph)==(1,5,0x3d000)
assert struct.unpack_from('<QQ',src,ph+32)==(0x1aa8e1,)*2
struct.pack_into('<QQ',out,ph+32,*([end-0x3d000]*2))
for at,name,orig in [(0xbe73f,'arrival',0x1e4270),(0xdcdf9,'reconnect',0x1e4270),(0xe139e,'touch',0xbd790)]:
 assert src[at:at+5]==b'\xe8'+struct.pack('<i',orig-at-5)
 struct.pack_into('<i',out,at+1,sym[name]-at-5)
dest=Path('release-app/usr/bin/moonlight')
with dest.open('xb') as f:f.write(out)
dest.chmod(0o700)
