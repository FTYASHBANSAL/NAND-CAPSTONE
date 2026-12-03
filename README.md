# Nand2Tetris Capstone — Make the Computer Draw a Box

**Student:** Yash Bansal · **Roll No.:** 2501730230 · **Section:** D  
**Programme:** B.Tech CSE (AI & ML) · **Subject:** Nand2Tetris  
**Personal number:** **K = 30**

This repository contains the individual capstone implementation organised in the required `capstone/` folder. The assignment has three parts: build the Hack computer, write a Python Hack assembler, and create a keyboard-controlled box program.

## Exact box for K = 30

- Top row: **30**
- Height: **20 rows**
- Width: **16 × ((30 mod 4) + 1) = 48 pixels**
- Horizontal position: **left edge (x = 0)**
- First screen word: **SCREEN + 32 × 30 = 17344**
- Width in memory: **3 words per row**
- Total target words: **60**

The program draws the black rectangle while a key is held and clears the same rectangle when the key is released.

## K-dependent assembler feature

`K mod 3 = 30 mod 3 = 0`. Therefore the assembler writes every user-defined label and variable, with its resolved address, to `capstone/symbols.txt`.

## Repository layout

```text
NAND-CAPSTONE/
├── capstone/
│   ├── CPU.hdl
│   ├── Memory.hdl
│   ├── Computer.hdl
│   ├── assembler.py
│   ├── Box.asm
│   ├── Box.hack
│   ├── symbols.txt
│   ├── docs/
│   ├── tests/
│   └── evidence/
└── README.md
```

## Assemble Box.asm using the student's assembler

Run from the repository root:

```bash
python capstone/assembler.py capstone/Box.asm -o capstone/Box.hack --k 30 --symbols capstone/symbols.txt
```

The assembler strips comments and blank lines, records labels in pass one, and translates A/C instructions and allocates variables in pass two. Variables start at RAM address 16. For K = 30 it creates `symbols.txt`.

Run the included unit tests:

```bash
python -m unittest discover -s capstone/tests -v
```

## Required validation before submission

1. Run the five official HDL tests: CPU.tst, Memory.tst, ComputerAdd.tst, ComputerMax.tst and ComputerRect.tst.
2. Compare this assembler's output for Add.asm, Max.asm, Rect.asm and Pong.asm with the official assembler output using `capstone/compare_official.py`.
3. Run Box.asm in the Nand2Tetris CPU Emulator and capture the box while a key is pressed and after it is released.
4. Add genuine screenshots to `capstone/evidence/` and complete the 3–4 page report.

**Important:** The HDL and assembler source files are included, but the official simulator tests, official-assembler comparisons and visual screenshots must still be run/captured in the course environment. The report should only mark those checks complete after you have done them.

See [capstone/docs/official-brief.md](capstone/docs/official-brief.md), [design notes](capstone/docs/design.md) and [verification plan](capstone/docs/test-plan.md).
