.intel_syntax noprefix
.text
# SDL 3.4.18 Deck UpdateDevice, before comparing last_button_state (rax).
# Local ValveInReport at rsp+32. Preserve native right click and all other bits.
test DWORD PTR [rsp+40], 0x100000
jz finish
test eax, 0x40000
jnz held
cmp WORD PTR [rsp+90], PRESS
jb finish
jmp down
held:
cmp WORD PTR [rsp+90], RELEASE
jb finish
down:
or DWORD PTR [rsp+40], 0x40000
finish:
cmp QWORD PTR [rsp+40], rax
