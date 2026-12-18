import os
import sys
import unittest

SRC = os.path.join(os.path.dirname(__file__), "..", "src")
sys.path.insert(0, os.path.abspath(SRC))

from assembler import AssemblerError, assemble, parse_row
from formatting import format_fields

PROGRAM = os.path.join(os.path.dirname(__file__), "spec_program.csv")

EXPECTED_FIELDS = [
    "A=44, B=10, C=487",
    "A=98, B=6, C=12, D=2",
    "A=13, B=7, C=108, D=5",
    "A=80, B=3, C=13",
]


class FieldsTest(unittest.TestCase):

    def test_spec_fields(self):
        program = assemble(PROGRAM)
        result = [format_fields(item) for item in program]
        self.assertEqual(result, EXPECTED_FIELDS)

    def test_unknown_command(self):
        with self.assertRaises(AssemblerError):
            parse_row(["jump", "1"], 1)

    def test_value_out_of_range(self):
        with self.assertRaises(AssemblerError):
            parse_row(["sgn", "16", "0"], 1)


if __name__ == "__main__":
    unittest.main()
