# Design notes

## Screen layout for K = 30

The Hack screen is 512 pixels wide and 256 pixels high. Each 16-bit screen word controls 16 horizontal pixels, giving 32 words per row.

This project uses the following deterministic mapping:

- Screen row: `K` = 30
- Screen word-column: `K mod 16` = 14
- Pixel x-coordinate: `14 × 16 = 224`
- Pixel y-coordinate: `30`
- Width: 4 words = 64 pixels
- Height: K = 30 pixels

The first screen word is:

`SCREEN + (K × 32) + (K mod 16)`  
`16384 + (30 × 32) + 14 = 17358`

The box therefore occupies x = 224..287 and y = 30..59.

## Input handling

The program reads the memory-mapped keyboard register at address 24576 (`KBD`). A positive value means a key is pressed. The program then draws the box. When no key is pressed, it clears the same rectangle.

## Screen-memory loop

Each row uses four consecutive screen words. After writing those four words, the program advances by 28 words to reach the same horizontal position on the next row (32 words per row minus the four already written).

## K-aware assembler extension

`tools/k30_assembler.py` is a two-pass Hack assembler. In addition to the standard Hack predefined symbols, it defines:

- `K`: the personal value supplied on the command line (30 by default).
- `BOX_START`: `SCREEN + (K × 32) + (K mod 16)`.

This is the personal assembler feature: the source uses symbolic names while the assembler resolves the box's starting address from K. The assembler supports Hack A-instructions, C-instructions, labels, and RAM variables.

## Important scope note

The course screenshot supplied so far does not show the expanded Instructions accordion. This design implements the visible behaviour and a clearly documented K-aware assembler extension. If the instructor defines a different required assembler feature or different sub-part breakdown, that detail takes precedence and this implementation should be adjusted accordingly.
