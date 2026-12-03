# Verification plan — do not mark unchecked tests as passed

## Part A: official HDL tests
Run the supplied official test scripts in the Nand2Tetris Hardware Simulator:
- `CPU.tst`
- `Memory.tst`
- `ComputerAdd.tst`
- `ComputerMax.tst`
- `ComputerRect.tst`

Save genuine screenshots of each passing output under `capstone/evidence/part-a/`. The HDL files use built-in ALU, Register, PC, RAM16K, Screen, Keyboard and ROM32K chips; this should be disclosed in the report. These official tests have not yet been run in this repository session.

## Part B: assembler
Run:
```bash
python capstone/assembler.py capstone/Box.asm -o capstone/Box.hack --k 30 --symbols capstone/symbols.txt
python -m unittest discover -s capstone/tests -v
```
For the required comparison, first use the official course assembler to produce reference `.hack` files for Add.asm, Max.asm, Rect.asm and Pong.asm. Place the four `.asm` files in one folder and the official `.hack` files in another, then run:\n\n```bash\npython capstone/compare_official.py --asm-dir path/to/official/asm --hack-dir path/to/official/hack --k 30\n```\n\nThe helper compares every 16-bit instruction word. Save the comparison evidence under `capstone/evidence/part-b/`. Do not claim parity until all four programs report MATCH.

## Part C: CPU Emulator
1. Open `capstone/Box.asm` in the Nand2Tetris CPU Emulator.
2. Run the program.
3. With no key pressed, confirm the target region is clear.
4. Press and hold a key. Confirm a black box appears at the far left, beginning at row 30.
5. Release the key. Confirm the same box disappears.
6. Capture genuine screenshots of the pressed and released states in `capstone/evidence/part-c/`.

Expected box: x = 0..47, y = 30..49, width 48 pixels, height 20 pixels. The first screen word address is 17344. Exactly 60 screen words are set while drawing and cleared after release.

## Viva practice
Be ready to explain:
- why each Hack instruction is 16 bits;
- the two assembler passes and variable allocation from RAM[16];
- why K mod 3 selects symbols.txt;
- why 3 words make a 48-pixel width;
- why the row pointer skips 29 words after writing three;
- how the keyboard register controls the draw/clear branch.
