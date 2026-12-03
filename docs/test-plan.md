# Test plan

## Build

From the repository root:

```bash
python tools/k30_assembler.py src/asm/box.asm --k 30
```

Expected result: an assembly-success message and a generated `src/asm/box.hack` file.

## Hack Computer Simulator checks

1. Open the Nand2Tetris **CPU Emulator** used in the course.
2. Load `src/asm/box.asm` in the CPU Emulator; it will assemble the source for execution. The generated `box.hack` file is included for compatible tools.
3. Run the program.
4. With no key pressed, confirm the target rectangle is clear.
5. Press and hold a keyboard key; confirm a black rectangle appears.
6. Release the key; confirm the same rectangle clears.
7. Repeat with a different key.

## Expected geometry for this student

| Property | Expected value |
|---|---:|
| K | 30 |
| First screen word address | 17358 |
| Pixel x start | 224 |
| Pixel y start | 30 |
| Width | 64 pixels |
| Height | 30 pixels |
| Screen words per row | 4 |

Run the repository's automated checks from the root directory:\n\n```bash\npython -m unittest discover -s tests -v\n```\n\n## Additional assembler checks

- Assemble with default K and confirm K resolves to 30.
- Assemble with `--k 31` and confirm BOX_START changes to 17391.
- Confirm an unknown computation mnemonic produces a clear error.
- Confirm labels resolve to ROM addresses and variables are allocated from RAM[16].

## Evidence to add before submission

Capture actual screenshots from the Hack simulator showing:
- the program loaded and running,
- the box visible while a key is held,
- the cleared state after key release,
- successful assembler output.

Do not use mock screenshots; the evidence should come from an actual run.
