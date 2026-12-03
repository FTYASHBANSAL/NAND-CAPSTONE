# K-30 | Make the Computer Draw a Box

An individual Nand2Tetris capstone that explores keyboard input, screen memory and Hack Assembly on the Hack computer.

The program is designed to display a black rectangle while a key is pressed and clear that rectangle when the key is released. The box geometry is personalised using **K = 30**, and the repository includes a small two-pass Hack assembler with K-aware predefined symbols.

## Student details

| Field | Details |
|---|---|
| Name | **Yash Bansal** |
| Roll number | **2501730230** |
| Section | **D** |
| Programme | **B.Tech – CSE (AI & ML)** |
| Subject | **Nand2Tetris** |
| Project | **Make the Computer Draw a Box** |
| Personal number | **K = 30** |

## Assignment objective

The visible course brief asks for an individual Hack computer project, completed in three small parts, that displays a black box while a key is pressed. It also specifies that the box position and one assembler feature depend on the last two digits of the student's roll number.

For roll number **2501730230**, the personal number is:

```text
K = 30
```

## Implementation

The Hack Assembly program polls the memory-mapped keyboard register (`KBD`). If a key is pressed, it writes all-one words to the selected screen-memory region, making the rectangle black. When no key is pressed, it writes zeroes to the same region.

For this implementation, K determines the box's vertical position, horizontal word-column and height:

- Screen row: `K = 30`
- Screen word-column: `K mod 16 = 14`
- Pixel position: `(224, 30)`
- Size: `64 × 30` pixels

The assembler extension defines `K` and the derived `BOX_START` symbol. The assembly source uses these symbols instead of hard-coding the student's screen address.

## Repository contents

```text
NAND-CAPSTONE/
├── README.md
├── docs/
│   ├── assignment-brief.md
│   ├── implementation-plan.md
│   ├── design.md
│   └── test-plan.md
├── src/
│   └── asm/
│       └── box.asm
└── tools/
    └── k30_assembler.py
```

## Requirements

- Python 3.8 or later (for the included assembler script).
- Nand2Tetris Hack Computer Simulator / CPU Emulator for running and observing the program.

## Assemble

Run from the repository root:

```bash
python tools/k30_assembler.py src/asm/box.asm --k 30
```

This creates `src/asm/box.hack`, a 16-bit machine-code file containing the assembled program.

To try another K value for checking the assembler's personalisation:

```bash
python tools/k30_assembler.py src/asm/box.asm --k 31
```

The submitted student configuration remains **K = 30**.

## Testing

Follow the steps in [docs/test-plan.md](docs/test-plan.md). The key checks are:

1. With no key pressed, the box region is clear.
2. While a key is pressed, a black rectangle appears.
3. When the key is released, the same rectangle is cleared.
4. The assembler resolves K and BOX_START from the selected K value.

## Project notes

- [Visible assignment brief](docs/assignment-brief.md)
- [Design and memory-map explanation](docs/design.md)
- [Implementation checklist](docs/implementation-plan.md)
- [Testing procedure](docs/test-plan.md)

## Academic integrity and evidence

This repository is intended to document my individual capstone implementation. Simulator screenshots and final test observations should be captured from an actual run and added before submission. The detailed sub-part instructions were not visible in the initial course-page photograph, so the final implementation should be checked against the expanded Instructions section supplied by the instructor.

---
**Yash Bansal** · 2501730230 · Section D  
B.Tech – Computer Science and Engineering (AI & ML) · Nand2Tetris
