# Official capstone requirements (transcribed)

**Project:** Make the Computer Draw a Box  
**Marks:** 10 · Individual work · CO1–CO4 · Deadline: 30 November 2026

## Personal number
Roll number **2501730230** gives **K = 30**.

## Part A — Build the computer
Join the lab chips into `CPU.hdl`, `Memory.hdl` and `Computer.hdl`. Test using the official `CPU.tst`, `Memory.tst`, `ComputerAdd.tst`, `ComputerMax.tst` and `ComputerRect.tst`. Take a screenshot of each result. Built-in chips may be used if an older chip does not work, but this must be stated in the report.

## Part B — Python assembler
Implement a two-pass Hack assembler:
1. Remove comments and blank lines and record label locations.
2. Translate instructions into 16-bit words; allocate new variables from RAM address 16 upward.
3. Test on `Add.asm`, `Max.asm`, `Rect.asm` and `Pong.asm`; output must match the official assembler.

K-dependent extension: **K mod 3 = 0**, therefore save all labels and variables with their addresses in `symbols.txt`.

## Part C — Box program
Write `Box.asm`:
- top row = K = 30
- height = 20 rows
- width = 16 × ((K mod 4) + 1) = 48 pixels
- left edge of screen (x = 0)
- draw while any key is pressed; clear after release
- assemble with the student's own Part B assembler and run in CPU Emulator.

## Submission
A `capstone/` folder containing HDL files, `assembler.py`, `Box.asm`, and `Box.hack`; plus a 3–4 page report containing student details, K, box size, test screenshots, box screenshot and one paragraph about a mistake fixed.

## Viva and marking
Five-minute viva with a small live code change. Marks: Part A 2.5, Part B 3, Part C 2.5, viva 2.
