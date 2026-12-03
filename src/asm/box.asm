// K-30: Make the Computer Draw a Box
// Hack Assembly program for the Nand2Tetris Hack computer.
//
// Student-specific symbols supplied by tools/k30_assembler.py:
//   K         = 30
//   BOX_START = SCREEN + (K * 32) + (K % 16)
//
// Box geometry:
//   x word offset = K mod 16 = 14  (pixel x = 224)
//   y             = K = 30
//   width         = 4 words = 64 pixels
//   height        = K = 30 pixels
//
// Behaviour: draw the black box while any key is pressed;
// clear this same rectangle when no key is pressed.

(LOOP)
    @KBD
    D=M
    @DRAW
    D;JGT
    @CLEAR
    0;JMP

(DRAW)
    @BOX_START
    D=A
    @R13
    M=D
    @K
    D=A
    @R14
    M=D

(DRAW_ROW)
    @4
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

    // Four words were written. Skip the remaining 28 words in this row.
    @28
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
    @BOX_START
    D=A
    @R13
    M=D
    @K
    D=A
    @R14
    M=D

(CLEAR_ROW)
    @4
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

    // Advance to the same four-word span on the next screen row.
    @28
    D=A
    @R13
    M=D+M
    @R14
    MD=M-1
    @CLEAR_ROW
    D;JGT
    @LOOP
    0;JMP
