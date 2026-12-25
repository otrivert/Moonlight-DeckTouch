import ctypes as c,mmap,struct as s
from pathlib import Path
b=Path('release-app/usr/bin/moonlight').read_bytes()
m=mmap.mmap(-1,0x790000,prot=7)
m[:0x1e8000]=b[:0x1e8000]
m[0x1f6494:0x1f6497]=b[0x1f6494:0x1f6497]
m[0x78213c]=1
m[0x782138]=2
p=c.addressof(c.c_char.from_buffer(m))
def write(off,data):m[off:off+len(data)]=data
def stub(off,f):write(off,b'\x48\xb8'+s.pack('<Q',c.cast(f,c.c_void_p).value)+b'\xff\xe0')
P=c.c_void_p
packet=c.create_string_buffer(120)
events=[]
@c.CFUNCTYPE(c.c_int,P,P)
def poll(q,dst):
 c.c_void_p.from_address(dst).value=c.addressof(packet)
 return 0
@c.CFUNCTYPE(c.c_int,P,P,P)
def offer(q,ptr,item):
 events.append(s.unpack_from('<BBBBIfff',packet.raw,48))
 return 0
@c.CFUNCTYPE(None,c.c_int,P,c.c_int)
def arrival(mask,state,power):events.append((mask,state,power))
stub(0x190c60,poll)
stub(0x190b30,offer)
stub(0x1e4270,arrival)
write(0x463b0,bytes.fromhex('b8de280000c3'))
write(0x46ef0,bytes.fromhex('b805120000c3'))
def target(site):return site+5+s.unpack_from('<i',b,site+1)[0]
handler=c.create_string_buffer(64+104*16)
h=c.addressof(handler)
state=h+64+104*3
s.pack_into('<QiH',handler,state-h,12345,71,3)
for site in [0xbe73f,0xdcdf9]:
 # Emulate the two caller register layouts
 code=bytes.fromhex('5341564883ec08')+bytes.fromhex('4889cb' if site==0xbe73f else '4989ce')+b'\x48\xb8'+s.pack('<Q',p+target(site))+bytes.fromhex('ffd04883c408415e5bc3')
 write(0x1000,code)
 c.CFUNCTYPE(None,c.c_int,P,c.c_int,P)(p+0x1000)(8,state,2,h)
 assert events==[(8,state,2),(3,2,0,0,0,0,0,0),(3,2,0,0,1,0,0,0)],events
 events.clear()
touch=c.CFUNCTYPE(None,P,P)(p+target(0xe139e))
for deck in [True,False]:
 if not deck:write(0x46ef0,bytes.fromhex('31c0c3'))
 for typ,event in [(0x656,1),(0x657,3),(0x658,2)]:
  buf=c.create_string_buffer(s.pack('<6Ifff',typ,0,71,0,0,0,0,0,0)[:20]+s.pack('<fff',.25,.75,.5))
  touch(h,buf)
  expected=[(3,event,0,0,0,.25,.75,.5)]
  if deck and event==2:expected.extend((3,2,0,0,i,.25,.75,0) for i in [0,1])
  assert events==expected,events
  events.clear()
print('PASS arrival/reconnect and actual Moonlight packet construction, non-Deck passthrough')
