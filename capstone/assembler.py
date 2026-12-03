#!/usr/bin/env python3
"""Two-pass Hack assembler for Yash Bansal's Nand2Tetris capstone.

K-dependent extension for this roll number:
    K = 30, so K % 3 == 0.
    The assembler writes every user-defined label and variable address
    to symbols.txt after a successful assembly.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

COMP = {
    "0":"0101010", "1":"0111111", "-1":"0111010",
    "D":"0001100", "A":"0110000", "M":"1110000",
    "!D":"0001101", "!A":"0110001", "!M":"1110001",
    "-D":"0001111", "-A":"0110011", "-M":"1110011",
    "D+1":"0011111", "A+1":"0110111", "M+1":"1110111",
    "D-1":"0001110", "A-1":"0110010", "M-1":"1110010",
    "D+A":"0000010", "D+M":"1000010",
    "D-A":"0010011", "D-M":"1010011",
    "A-D":"0000111", "M-D":"1000111",
    "D&A":"0000000", "D&M":"1000000",
    "D|A":"0010101", "D|M":"1010101",
}
DEST = {"":"000", "M":"001", "D":"010", "MD":"011",
        "A":"100", "AM":"101", "AD":"110", "AMD":"111"}
JUMP = {"":"000", "JGT":"001", "JEQ":"010", "JGE":"011",
        "JLT":"100", "JNE":"101", "JLE":"110", "JMP":"111"}
SYMBOL = re.compile(r"^[A-Za-z_.$:][A-Za-z0-9_.$:]*$")
LABEL = re.compile(r"^\(([A-Za-z_.$:][A-Za-z0-9_.$:]*)\)$")


class AssemblyError(Exception):
    pass


def predefined_symbols():
    table = {"SP":0, "LCL":1, "ARG":2, "THIS":3, "THAT":4,
             "SCREEN":16384, "KBD":24576}
    table.update({f"R{i}":i for i in range(16)})
    return table


def source_lines(source):
    """Return (original_line_number, cleaned_instruction) pairs."""
    result = []
    for number, raw in enumerate(source.splitlines(), 1):
        code = raw.split("//", 1)[0].strip()
        if code:
            result.append((number, re.sub(r"\s+", "", code)))
    return result


def encode_c_instruction(text, line_number):
    if text.count("=") > 1 or text.count(";") > 1:
        raise AssemblyError(f"Line {line_number}: invalid instruction")
    if "=" in text:
        dest, remainder = text.split("=", 1)
        if not dest:
            raise AssemblyError(f"Line {line_number}: invalid instruction")
    else:
        dest, remainder = "", text
    if ";" in remainder:
        comp, jump = remainder.split(";", 1)
        if not comp or not jump:
            raise AssemblyError(f"Line {line_number}: invalid instruction")
    else:
        comp, jump = remainder, ""
    if dest not in DEST or comp not in COMP or jump not in JUMP:
        raise AssemblyError(f"Line {line_number}: invalid instruction")
    return "111" + COMP[comp] + DEST[dest] + JUMP[jump]


def assemble(source, k=30, symbols_path=None):
    if not 0 <= k <= 99:
        raise AssemblyError("K must be a two-digit value from 00 to 99.")
    lines = source_lines(source)
    symbols = predefined_symbols()
    user_symbols = {}
    rom_address = 0

    # Pass 1: record labels. A duplicate label is ignored after its first
    # definition; for K mod 3 == 2, the assignment-specific warning is shown.
    for line_number, instruction in lines:
        if instruction.startswith("(") or instruction.endswith(")"):
            match = LABEL.fullmatch(instruction)
            if not match:
                raise AssemblyError(f"Line {line_number}: invalid label declaration")
            name = match.group(1)
            if name in symbols or name in user_symbols:
                if k % 3 == 2:
                    print(f"Warning: Line {line_number}: label '{name}' is written twice; first definition kept.",
                          file=sys.stderr)
                continue
            user_symbols[name] = rom_address
            symbols[name] = rom_address
        else:
            rom_address += 1

    if rom_address > 32768:
        raise AssemblyError("Program exceeds the 32K ROM address space.")

    # Pass 2: translate A- and C-instructions and allocate variables from RAM[16].
    machine_code = []
    next_variable = 16
    for line_number, instruction in lines:
        if instruction.startswith("(") or instruction.endswith(")"):
            continue
        if instruction.startswith("@"):
            token = instruction[1:]
            if not token:
                raise AssemblyError(f"Line {line_number}: invalid instruction")
            if token.isdigit():
                value = int(token)
            elif SYMBOL.fullmatch(token):
                if token not in symbols:
                    if next_variable > 16383:
                        raise AssemblyError(f"Line {line_number}: variable address space exhausted")
                    symbols[token] = next_variable
                    user_symbols[token] = next_variable
                    value = next_variable
                    next_variable += 1
                else:
                    value = symbols[token]
            else:
                raise AssemblyError(f"Line {line_number}: invalid instruction")
            if not 0 <= value <= 32767:
                raise AssemblyError(f"Line {line_number}: A-instruction value is outside 0..32767")
            machine_code.append(f"{value:016b}")
        else:
            machine_code.append(encode_c_instruction(instruction, line_number))

    # K mod 3 == 0: save every user label and variable with its resolved address.
    if k % 3 == 0:
        destination = Path(symbols_path) if symbols_path else Path("symbols.txt")
        rows = ["# User-defined Hack symbols: label/variable address",
                "# Predefined symbols (R0-R15, SCREEN, KBD, etc.) are not listed."]
        rows.extend(f"{name} {address}" for name, address in sorted(user_symbols.items()))
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text("\n".join(rows) + "\n", encoding="utf-8")

    return machine_code, user_symbols


def main():
    parser = argparse.ArgumentParser(description="Two-pass Hack assembler (K=30 capstone).")
    parser.add_argument("input", type=Path, help="input .asm file")
    parser.add_argument("-o", "--output", type=Path, help="output .hack file")
    parser.add_argument("--k", type=int, default=30, help="last two roll-number digits; default 30")
    parser.add_argument("--symbols", type=Path, default=Path("symbols.txt"),
                        help="symbols output path when K mod 3 is 0")
    args = parser.parse_args()
    output = args.output or args.input.with_suffix(".hack")
    try:
        source = args.input.read_text(encoding="utf-8")
        machine_code, user_symbols = assemble(source, args.k, args.symbols)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text("\n".join(machine_code) + "\n", encoding="utf-8")
    except (OSError, AssemblyError) as error:
        print(f"Assembly failed: {error}", file=sys.stderr)
        return 1
    print(f"Assembly successful: {len(machine_code)} instructions -> {output}")
    if args.k % 3 == 0:
        print(f"K mod 3 = 0: symbol table written to {args.symbols}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
