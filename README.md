# K-30 | Make the Computer Draw a Box

An individual Nand2Tetris capstone exploring how keyboard input, screen memory and Hack Assembly work together on the Hack computer.

> **The idea:** while a key is being pressed, the Hack computer should display a black box on its screen. The project is built in small stages so that the behaviour can be understood and tested rather than treated as a finished black-box program.

## Student

| Detail | Information |
|---|---|
| Name | **Yash Bansal** |
| Roll number | **2501730230** |
| Section | **D** |
| Programme | **B.Tech – Computer Science and Engineering (AI & ML)** |
| Subject | **Nand2Tetris** |
| Project | **Make the Computer Draw a Box** |
| Personal number | **K = 30** |

## Assignment brief

This is an individual capstone for the Hack computer. The visible assignment brief specifies three small parts and asks for a black box to appear while a key is pressed.

The brief also makes each student's implementation slightly different:

- **K** is the last two digits of the roll number.
- The box position must depend on K.
- One assembler feature must also depend on K.
- K must be stated on the first page of the report.

For roll number **2501730230**, the personal number is **K = 30**.

## What this project is about

The Hack platform gives a useful way to see the relationship between a program and the hardware model it controls. This project uses that idea in a small visual task: read the keyboard state, decide what should be shown, and update the screen memory accordingly.

The work is being organised around three concerns:

1. **Input** – detect whether a key is currently pressed.
2. **Screen output** – draw the required black box and handle the no-key state.
3. **Personalisation** – use K = 30 for the required position and assembler-dependent behaviour.

The exact sub-part requirements and the K-specific assembler rule will be followed from the full Instructions section provided with the course assignment. They will not be guessed.

## Repository layout

```text
NAND-CAPSTONE/
├── README.md
├── docs/
│   ├── assignment-brief.md
│   └── implementation-plan.md
├── src/
│   ├── asm/
│   └── tools/
├── tests/
└── report/
```

The folders are reserved for the Hack Assembly source, any required assembler/tooling work, test evidence and the final report. Files will be added as each part is implemented and checked.

## Tools

- **Nand2Tetris Hack Computer Simulator** – to run and inspect the program.
- **Hack Assembly Language** – for low-level control of the Hack computer.
- **Git and GitHub** – to track the work and submit the repository.

## Running the project

The run instructions will be added with the completed source files. The intended workflow is to open the relevant `.asm` file in the Hack simulator, assemble it, run the program, and verify the key-pressed and key-released states.

## Verification checklist

- [ ] The program assembles without errors.
- [ ] A black box appears while a key is pressed.
- [ ] The screen returns to the required state after the key is released.
- [ ] The box position uses **K = 30**.
- [ ] The required assembler feature uses **K = 30**.
- [ ] Each of the three assignment parts has been tested.
- [ ] The PDF report includes K = 30 on its first page and documents the implementation and results.

## Academic note

This repository is the record of my individual capstone work. The code, explanations and test results will be kept together so that the implementation can be followed and demonstrated during evaluation.
