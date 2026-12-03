import unittest
from pathlib import Path

from tools.k30_assembler import assemble


class K30AssemblerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = (Path(__file__).parents[1] / "src" / "asm" / "box.asm").read_text(
            encoding="utf-8"
        )

    def test_student_symbols_are_derived_from_k30(self):
        machine_code, symbols = assemble(self.source, 30)
        self.assertEqual(symbols["K"], 30)
        self.assertEqual(symbols["BOX_START"], 17358)
        self.assertEqual(len(machine_code), 68)

    def test_box_start_changes_when_k_changes(self):
        _, symbols = assemble(self.source, 31)
        self.assertEqual(symbols["K"], 31)
        self.assertEqual(symbols["BOX_START"], 17391)

    def test_every_instruction_is_a_16_bit_word(self):
        machine_code, _ = assemble(self.source, 30)
        self.assertTrue(all(len(word) == 16 for word in machine_code))
        self.assertTrue(all(set(word) <= {"0", "1"} for word in machine_code))

    def test_unknown_computation_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown comp mnemonic"):
            assemble("@1\nD=Q\n", 30)

    def test_out_of_range_k_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "K must be between"):
            assemble(self.source, 0)


if __name__ == "__main__":
    unittest.main()
