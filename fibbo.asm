imm 1
copy r0 r1
loop:
    add
    copy r3 out
    copy r1 r2
    copy r3 r1
    imm loop
    jmp
