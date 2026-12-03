# Implementation and submission checklist

## Part A — HDL computer
- [x] Add CPU.hdl, Memory.hdl and Computer.hdl using documented built-in chips.
- [ ] Run CPU.tst and save screenshot.
- [ ] Run Memory.tst and save screenshot.
- [ ] Run ComputerAdd.tst and save screenshot.
- [ ] Run ComputerMax.tst and save screenshot.
- [ ] Run ComputerRect.tst and save screenshot.
- [ ] Record built-in chips used in the report.

## Part B — assembler
- [x] Two-pass label and instruction handling.
- [x] Allocate variables from RAM[16].
- [x] K = 30 gives K mod 3 = 0; save labels and variables to symbols.txt.
- [x] Clear line-numbered errors.
- [x] Duplicate-label warning implemented for K mod 3 = 2.
- [ ] Compare Add.asm, Max.asm, Rect.asm and Pong.asm output byte-for-byte with the official assembler.

## Part C — box
- [x] K = 30: row 30, 20 rows, 48 pixels wide, left edge.\n- [x] Included assembler unit tests and Box.hack regeneration pass in GitHub Actions.
- [x] Box.asm and own-assembler Box.hack included.
- [ ] Run in CPU Emulator and capture pressed/released screenshots.

## Report and viva
- [ ] Prepare 3–4 page report with genuine screenshots.
- [ ] Add one honest paragraph describing a mistake fixed.
- [ ] Practise changing the box position during viva.
