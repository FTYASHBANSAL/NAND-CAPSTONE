# Design and calculations

## Student-specific values
- Roll number: 2501730230
- K = 30
- K mod 3 = 0, so the assembler writes `symbols.txt`.
- K mod 4 = 2, so width = 16 × (2 + 1) = 48 pixels.

## Box memory layout
The Hack screen has 32 words per row and each word controls 16 horizontal pixels. The requested box starts at the left edge, so each row uses the first three screen words.

- First screen row: 30
- Last screen row: 49
- First screen word: SCREEN + (32 × 30) = 16384 + 960 = **17344**
- Words per row: 48 / 16 = **3**
- Rows: **20**
- Total screen words written per state: 3 × 20 = **60**

After writing three words in a row, the program advances by 29 words to reach the first word of the next row.

## Part A architecture
- `CPU.hdl` connects the ALU, A and D registers, memory interface and program counter.
- `Memory.hdl` maps RAM16K, Screen and Keyboard into the Hack address space.
- `Computer.hdl` connects CPU, Memory and ROM32K.
- The HDL uses course-provided built-in chips for ALU, Register, PC, RAM16K, Screen, Keyboard and ROM32K. This is disclosed because the brief permits built-in chips where older chips are unavailable or not working.

## Part B assembler
The assembler uses two passes. Pass 1 records label ROM addresses. Pass 2 translates A/C instructions and allocates unseen variables beginning at RAM[16]. For K = 30, K mod 3 = 0, so all user-defined labels and variables are written to `symbols.txt`.

## Part C program
The program repeatedly reads KBD. A positive keyboard value enters the drawing loop; no key enters the clearing loop. Both loops touch exactly the same 60 screen words, so the box disappears when the key is released.
