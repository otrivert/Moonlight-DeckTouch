.intel_syntax noprefix
.text
# Use the local left-touch bit as the pressure latch. Left touch output is disabled.
test DWORD PTR [rsp+40],0x80000
jz right
test eax,0x80000
jnz leftheld
cmp WORD PTR [rsp+88],PRESS
jae axes
jmp clear
leftheld:
cmp WORD PTR [rsp+88],RELEASE
jae axes
clear:
and DWORD PTR [rsp+40],0xfff7ffff
jmp right
axes:
# Don't override an active physical D-pad
test DWORD PTR [rsp+40],0xf00
jnz right
movsx edx, WORD PTR [rsp+48]
movsx ecx, WORD PTR [rsp+50]
mov r8d,edx
neg r8d
cmovs r8d,edx
mov r9d,ecx
neg r9d
cmovs r9d,ecx
mov r10d,r8d
cmp r8d,r9d
cmovb r10d,r9d
cmp r10d,7500
jb right
# tan(22.5 degrees) ~= 414/1000
imul r10d,r10d,414
imul r8d,r8d,1000
imul r9d,r9d,1000
cmp r8d,r10d
jb vertical
test edx,edx
js west
or BYTE PTR [rsp+41],2
jmp vertical
west:
or BYTE PTR [rsp+41],4
vertical:
cmp r9d,r10d
jb right
test ecx,ecx
js south
or BYTE PTR [rsp+41],1
jmp right
south:
or BYTE PTR [rsp+41],8
right:
.include "pressure.S"
