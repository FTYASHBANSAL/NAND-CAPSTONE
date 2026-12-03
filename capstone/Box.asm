// Yash Bansal | Roll No. 2501730230 | K = 30
// Part C: Box.asm
// Required geometry:
//   top row = K = 30
//   height = 20 rows
//   width = 16 * ((K mod 4) + 1) = 16 * 3 = 48 pixels
//   left edge = x = 0, so 3 consecutive screen words per row
//   SCREEN row r starts at SCREEN + 32*r
// First word = 16384 + 32*30 = 17344
//
// Hold any key to draw; release all keys to clear.

(LOOP)
    @KBD
    D=M
    @DRAW
    D;JGT
    @CLEAR
    0;JMP

(DRAW)
    @17344
    D=A
    @R13
    M=D
    @20
    D=A
    @R14
    M=D

(DRAW_ROW)
    @3
    D=A
    @R15
    M=D

(DRAW_WORD)
    @R13
    A=M
    M=-1
    @R13
    M=M+1
    @R15
    MD=M-1
    @DRAW_WORD
    D;JGT

    // 32 words per screen row; 3 already written, so skip 29.
    @29
    D=A
    @R13
    M=D+M
    @R14
    MD=M-1
    @DRAW_ROW
    D;JGT
    @LOOP
    0;JMP

(CLEAR)
    @17344
    D=A
    @R13
    M=D
    @20
    D=A
    @R14
    M=D

(CLEAR_ROW)
    @3
    D=A
    @R15
    M=D

(CLEAR_WORD)
    @R13
    A=M
    M=0
    @R13
    M=M+1
    @R15
    MD=M-1
    @CLEAR_WORD
    D;JGT

    @29
    D=A
    @R13
    M=D+M
    @R14
    MD=M-1
    @CLEAR_ROW
    D;JGT
    @LOOP
    0;JMP
