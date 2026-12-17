from collections import namedtuple

Field = namedtuple("Field", "name shift width")
Command = namedtuple("Command", "opcode size fields")

OPCODE_NAME = "A"
OPCODE_SHIFT = 0
BYTE_ORDER = "little"

COMMANDS = {
    "load_const": Command(44, 4, (
        Field("B", 7, 4), Field("C", 11, 20))),
    "read": Command(98, 4, (
        Field("B", 7, 11), Field("C", 18, 4), Field("D", 22, 4))),
    "write": Command(13, 4, (
        Field("B", 7, 4), Field("C", 11, 11), Field("D", 22, 4))),
    "sgn": Command(80, 2, (
        Field("B", 7, 4), Field("C", 11, 4))),
}
