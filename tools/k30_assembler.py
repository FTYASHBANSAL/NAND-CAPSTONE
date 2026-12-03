#!/usr/bin/env python3
"""Small two-pass Hack assembler with K-specific predefined symbols.

The assignment-specific K symbol is injected into the symbol table. BOX_START
is derived from K, so the assembly source remains readable and student-specific.
This tool assembles the standard Hack A- and C-instructions and label symbols.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "M": "1110000",
    "!D": "0001101", "!A": "0110001", "!M": "1110001",
    "-D": "0001111", "-A": "0110011", "-M": "1110011",
    "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
    "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101",
}
DEST = {"": "000", "M": "001", "D": "010", "MD": "011",
        "A": "100", "AM": "101", "AD": "110", "AMD": "111"}
JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
        "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}
SYMBOL_RE = re.compile(r"^[A-Za-z_.$:][A-Za-z0-9_.$:]*$")


def clean_lines(source: str):
    for line_no, raw in enumerate(source.splitlines(), 1):
        line = raw.split("//", 1)[0].strip()
        if line:
            yield line_no, re.sub(r"\s+", "", line)


def predefined_symbols(k: int):
    symbols = {"SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
               "SCREEN": 16384, "KBD": 24576}
    symbols.update({f"R{i}": i for i in range(16)})
    # Assignment extension: K is a predefined, student-specific symbol.
    # The box begins at row K and word-column (K mod 16).
    symbols["K"] = k
    symbols["BOX_START"] = 16384 + (k * 32) + (k % 16)
    return symbols


def assemble(source: str, k: int = 30):
    if not 1 <= k <= 127:
        raise ValueError("K must be between 1 and 127 for this box layout.")
    lines = list(clean_lines(source))
    symbols = predefined_symbols(k)
    rom = 0

    # Pass 1: resolve labels to ROM addresses.
    for line_no, line in lines:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]
            if not SYMBOL_RE.match(label):
                raise ValueError(f"Line {line_no}: invalid label {label!r}")
            if label in symbols:
                raise ValueError(f"Line {line_no}: duplicate/reserved symbol {label!r}")
            symbols[label] = rom
        else:
            rom += 1
    if rom > 32768:
        raise ValueError("Program exceeds Hack ROM capacity.")

    # Pass 2: encode A- and C-instructions.
    output = []
    next_variable = 16
    for line_no, line in lines:
        if line.startswith("(") and line.endswith(")"):
            continue
        if line.startswith("@"):
            token = line[1:]
            if token.isdigit():
                value = int(token)
            elif SYMBOL_RE.match(token):
                if token not in symbols:
                    symbols[token] = next_variable
                    next_variable += 1
                value = symbols[token]
            else:
                raise ValueError(f"Line {line_no}: invalid A-instruction {line!r}")
            if not 0 <= value <= 32767:
                raise ValueError(f"Line {line_no}: A-instruction value out of range: {value}")
            output.append(f"{value:016b}")
            continue

        dest, sep, remainder = line.partition("=")
        if not sep:
            dest, remainder = "", line
        comp, sep, jump = remainder.partition(";")
        if not sep:
            jump = ""
        if dest not in DEST:
            raise ValueError(f"Line {line_no}: unknown dest mnemonic {dest!r}")
        if comp not in COMP:
            raise ValueError(f"Line {line_no}: unknown comp mnemonic {comp!r}")
        if jump not in JUMP:
            raise ValueError(f"Line {line_no}: unknown jump mnemonic {jump!r}")
        output.append("111" + COMP[comp] + DEST[dest] + JUMP[jump])

    return output, symbols


def main():
    parser = argparse.ArgumentParser(description="Assemble Hack .asm with a K-specific symbol.")
    parser.add_argument("input", type=Path, help="input .asm file")
    parser.add_argument("-o", "--output", type=Path, help="output .hack file")
    parser.add_argument("--k", type=int, default=30, help="personal K value (default: 30)")
    args = parser.parse_args()
    destination = args.output or args.input.with_suffix(".hack")
    try:
        machine_code, symbols = assemble(args.input.read_text(encoding="utf-8"), args.k)
        destination.write_text("\n".join(machine_code) + "\n", encoding="utf-8")
    except (OSError, ValueError) as exc:
        print(f"Assembly failed: {exc}", file=sys.stderr)
        return 1
    print(f"Assembly successful: {len(machine_code)} instructions -> {destination}")
    print(f"K = {args.k}; BOX_START = {symbols['BOX_START']}; box = 64 x {args.k} pixels")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
