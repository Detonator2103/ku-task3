import os
import sys
import tempfile
import unittest

SRC = os.path.join(os.path.dirname(__file__), "..", "src")
sys.path.insert(0, os.path.abspath(SRC))

from asm import main
from assembler import AssemblerError, assemble, parse_row
from encoder import encode, encode_program
from formatting import format_bytes, format_fields

PROGRAM = os.path.join(os.path.dirname(__file__), "spec_program.csv")

EXPECTED_FIELDS = [
    "A=44, B=10, C=487",
    "A=98, B=6, C=12, D=2",
    "A=13, B=7, C=108, D=5",
    "A=80, B=3, C=13",
]

EXPECTED_BYTES = [
    "0x2C, 0x3D, 0x0F, 0x00",
    "0x62, 0x03, 0xB0, 0x00",
    "0x8D, 0x63, 0x43, 0x01",
    "0xD0, 0x69",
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


class MachineCodeTest(unittest.TestCase):

    def test_spec_bytes(self):
        program = assemble(PROGRAM)
        result = [format_bytes(encode(item)) for item in program]
        self.assertEqual(result, EXPECTED_BYTES)

    def test_binary_file(self):
        with tempfile.TemporaryDirectory() as folder:
            target = os.path.join(folder, "out.bin")
            self.assertEqual(main([PROGRAM, target]), 0)
            with open(target, "rb") as result:
                data = result.read()
        self.assertEqual(data, encode_program(assemble(PROGRAM)))


if __name__ == "__main__":
    unittest.main()
