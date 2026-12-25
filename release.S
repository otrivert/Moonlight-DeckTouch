.intel_syntax noprefix
.text
.global arrival, reconnect, touch
# At these two call sites the SDL handler is in rbx and r14 respectively.
arrival:
 mov rcx,rbx
 jmp connect
reconnect:
 mov rcx,r14
connect:
 push r12
 push r13
 sub rsp,40
 mov r12,rcx
 mov r13,rsi
 call original_arrival
 pxor xmm0,xmm0
 movups [rsp],xmm0
 movups [rsp+16],xmm0
 mov eax,[r13+8]
 mov [rsp+8],eax
 mov DWORD PTR [rsp],0x658
 jmp check_device
touch:
 cmp DWORD PTR [rsi],0x658
 jne passthrough
 cmp QWORD PTR [rsi+12],0
 jne passthrough
 push r12
 push r13
 sub rsp,40
 mov r12,rdi
 mov r13,rsi
 call original_touch
 movups xmm0,[r13]
 movups xmm1,[r13+16]
 movups [rsp],xmm0
 movups [rsp+16],xmm1
 mov DWORD PTR [rsp+28],0
 mov eax,[rsp+8]
 lea r13,[r12+64]
 mov ecx,16
find:
 cmp [r13+8],eax
 je check_device
 add r13,104
 dec ecx
 jnz find
 jmp done
passthrough:
 jmp original_touch
check_device:
 mov rdi,[r13]
 test rdi,rdi
 jz done
 call vendor
 cmp ax,0x28de
 jne done
 mov rdi,[r13]
 call product
 cmp ax,0x1205
 jne done
 mov rdi,r12
 mov rsi,rsp
 call original_touch
 mov DWORD PTR [rsp+16],1
 mov rdi,r12
 mov rsi,rsp
 call original_touch
 mov eax,1
 mov edi,2
 lea rsi,[rip+msg]
 mov edx,msgend-msg
 syscall
done:
 add rsp,40
 pop r13
 pop r12
 ret
msg: .ascii "[Deck] requested touch UP 0+1\n"
msgend:
