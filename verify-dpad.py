import ctypes as c, mmap, random, shlex
from pathlib import Path
s=c.CDLL('./squashfs-root/usr/lib/libSDL2-2.0.so.0')
assert s.SDL_Init(0x2000)==0
assert str(Path('dpadlib/libSDL3.so.0').resolve()) in Path('/proc/self/maps').read_text()
# Run actual patched instructions on synthetic reports in a private test buffer.
blob=Path('dpadlib/libSDL3.so.0').read_bytes()
site=0x1e03b2
prefix=bytes.fromhex('4883ec6848897c24284889f0668954245a48894c241044894424306644894c2458')
suffix=bytes.fromhex('488b4c24100f9401488b4424284883c468c3')
buf=mmap.mmap(-1,len(blob),prot=7)
buf[:]=blob
buf[site-len(prefix):site]=prefix
buf[site+5:site+5+len(suffix)]=suffix
u=c.c_uint64
fn=c.CFUNCTYPE(u,u,u,c.c_uint16,c.c_void_p,c.c_uint32,c.c_uint16)(c.addressof(c.c_char.from_buffer(buf))+site-len(prefix))
eq=c.c_ubyte()
last=0
for i in range(30000):
 bits=random.getrandbits(64)&~0xf00
 if i%10==0: bits|=0x200
 x,y=[random.randint(-32768,32767) for _ in range(2)]
 if i<9:
  x,y=(i%3-1)*20000,(i//3-1)*20000
  bits=0x180000
 p,q=[random.choice([0,2999,3000,4999,5000,65535]) for _ in range(2)] if i>=9 else (5000,5000)
 expected=bits
 if bits&0x100000 and p>=(3000 if last&0x40000 else 5000):expected|=0x40000
 if q<(3000 if last&0x80000 else 5000):expected&=~0x80000
 m=max(abs(x),abs(y))
 if expected&0x80000 and not bits&0xf00 and m>=7500:
  if abs(x)>=m*414/1000:expected|=512 if x>0 else 1024
  if abs(y)>=m*414/1000:expected|=256 if y>0 else 2048
 got=fn(bits,last,p,c.byref(eq),(x&65535)|((y&65535)<<16),q)
 assert got==expected and eq.value==(expected==last),(got,expected)
 last=expected
print('pressure PASS')
class Guid(c.Structure): _fields_=[('data',c.c_ubyte*16)]
s.SDL_JoystickGetDeviceGUID.restype=Guid
idx=s.SDL_JoystickAttachVirtual(1,6,20,1)
assert idx>=0
guid=bytes(s.SDL_JoystickGetDeviceGUID(idx)).hex()
mapping=shlex.split((Path(__file__).resolve().parent/'play.sh').read_text().splitlines()[3])[5].split('=',1)[1]
assert s.SDL_GameControllerAddMapping((guid+','+mapping).encode())>=0
s.SDL_GameControllerOpen.restype=s.SDL_GameControllerGetJoystick.restype=c.c_void_p
pad=c.c_void_p(s.SDL_GameControllerOpen(idx))
joy=c.c_void_p(s.SDL_GameControllerGetJoystick(pad))
assert joy
for raw,logical in [(16,20),(4,4),(12,2),(13,7),(14,0),(15,3),(0,0),(1,1),(2,2),(3,3),(7,7),(17,None)]:
 for state in [1,0]:
  assert s.SDL_JoystickSetVirtualButton(joy,raw,state)==0
  s.SDL_GameControllerUpdate()
  got=[i for i in range(21) if s.SDL_GameControllerGetButton(pad,i)]
  assert got==([logical] if state and logical!=None else []),(raw,state,got)
print('mapping PASS')
s.SDL_GameControllerClose(pad)
s.SDL_JoystickDetachVirtual(idx)
s.SDL_Quit()
