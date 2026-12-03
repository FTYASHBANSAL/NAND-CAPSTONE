import tempfile
import unittest
from pathlib import Path

from capstone.assembler import assemble, AssemblyError


class CapstoneAssemblerTests(unittest.TestCase):
    def test_a_and_c_instructions_and_label(self):
        code, symbols = assemble("// comment\n(LOOP)\n@LOOP\n0;JMP\n", 30)
        self.assertEqual(code, ["0000000000000000", "1110101010000111"])
        self.assertEqual(symbols["LOOP"], 0)

    def test_variables_start_at_ram_16(self):
        code, symbols = assemble("@counter\nM=1\n@sum\nM=D\n", 30)
        self.assertEqual(code[0], "0000000000010000")
        self.assertEqual(code[2], "0000000000010001")
        self.assertEqual(symbols["counter"], 16)
        self.assertEqual(symbols["sum"], 17)

    def test_k30_writes_symbol_file(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "symbols.txt"
            _, symbols = assemble("(START)\n@value\n0;JMP\n", 30, target)
            saved = target.read_text(encoding="utf-8")
            self.assertIn("START 0", saved)
            self.assertIn("value 16", saved)

    def test_bad_instruction_has_original_line_number(self):
        with self.assertRaisesRegex(AssemblyError, "Line 3: invalid instruction"):
            assemble("// first\n@0\nD=Q\n", 30)

    def test_duplicate_label_warning_for_k_mod_3_two(self):
        # K=32 selects the duplicate-label warning extension.
        with tempfile.TemporaryDirectory() as folder:
            _, symbols = assemble("(LOOP)\n@0\n(LOOP)\n@LOOP\n", 32, Path(folder)/"symbols.txt")
            self.assertEqual(symbols["LOOP"], 0)


    def test_box_hack_matches_this_assembler(self):
        root = Path(__file__).parents[1]
        with tempfile.TemporaryDirectory() as folder:
            generated, _ = assemble(
                (root / "Box.asm").read_text(encoding="utf-8"),
                30,
                Path(folder) / "symbols.txt",
            )
        committed = (root / "Box.hack").read_text(encoding="utf-8").splitlines()
        self.assertEqual(generated, committed)

    def test_all_machine_words_are_16_bits(self):
        code, _ = assemble("@2\nD=A\n@3\nD=D+A\n", 30)
        self.assertTrue(all(len(word) == 16 for word in code))
        self.assertTrue(all(set(word) <= {"0", "1"} for word in code))


if __name__ == "__main__":
    unittest.main()
