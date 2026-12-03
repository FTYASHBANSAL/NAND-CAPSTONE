#!/usr/bin/env python3
"""Compare this assembler's output with official .hack reference files.

Keep the course-provided Add.asm, Max.asm, Rect.asm, Pong.asm in one folder
and the corresponding official-assembler .hack files in another folder.
"""
import argparse
import tempfile
from pathlib import Path

from capstone.assembler import assemble, AssemblyError

PROGRAMS = ("Add", "Max", "Rect", "Pong")


def main():
    parser = argparse.ArgumentParser(description="Byte-for-byte official assembler comparison.")
    parser.add_argument("--asm-dir", type=Path, required=True,
                        help="folder containing official Add.asm, Max.asm, Rect.asm and Pong.asm")
    parser.add_argument("--hack-dir", type=Path, required=True,
                        help="folder containing .hack outputs produced by the official assembler")
    parser.add_argument("--k", type=int, default=30)
    args = parser.parse_args()

    failed = False
    with tempfile.TemporaryDirectory() as temp:
        for name in PROGRAMS:
            asm_path = args.asm_dir / f"{name}.asm"
            official_path = args.hack_dir / f"{name}.hack"
            if not asm_path.is_file() or not official_path.is_file():
                print(f"{name}: MISSING — expected {asm_path} and {official_path}")
                failed = True
                continue
            try:
                machine, _ = assemble(
                    asm_path.read_text(encoding="utf-8"),
                    args.k,
                    Path(temp) / f"{name}-symbols.txt",
                )
            except (OSError, AssemblyError) as error:
                print(f"{name}: ASSEMBLY ERROR — {error}")
                failed = True
                continue
            ours = "\n".join(machine).strip().splitlines()
            official = [line.strip() for line in official_path.read_text(
                encoding="utf-8").splitlines() if line.strip()]
            if ours == official:
                print(f"{name}: MATCH ({len(ours)} instructions)")
            else:
                mismatch = next((i for i, pair in enumerate(zip(ours, official))
                                 if pair[0] != pair[1]), min(len(ours), len(official)))
                print(f"{name}: MISMATCH at instruction {mismatch + 1}; "
                      f"ours={len(ours)} words, official={len(official)} words")
                failed = True
    if failed:
        return 1
    print("All four official assembler comparisons matched.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
