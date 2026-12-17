import csv
from collections import namedtuple

from isa import COMMANDS, OPCODE_NAME

Instruction = namedtuple("Instruction", "name fields")

COMMENT_PREFIX = "#"


class AssemblerError(Exception):
    pass


def parse_value(text, field, line):
    try:
        value = int(text.strip(), 0)
    except ValueError:
        raise AssemblerError(f"строка {line}: '{text}' не число")
    if value not in range(1 << field.width):
        raise AssemblerError(
            f"строка {line}: {value} не помещается в поле "
            f"{field.name} ({field.width} бит)")
    return value


def parse_row(row, line):
    name = row[0].strip().lower()
    command = COMMANDS.get(name)
    if command is None:
        raise AssemblerError(f"строка {line}: неизвестная команда {name}")
    operands = row[1:]
    if len(operands) != len(command.fields):
        raise AssemblerError(
            f"строка {line}: {name} требует {len(command.fields)} операнда(ов)")
    fields = {OPCODE_NAME: command.opcode}
    for field, text in zip(command.fields, operands):
        fields[field.name] = parse_value(text, field, line)
    return Instruction(name, fields)


def is_skipped(row):
    return not row or not row[0].strip() or \
        row[0].strip().startswith(COMMENT_PREFIX)


def assemble(path):
    program = []
    with open(path, newline="", encoding="utf-8") as source:
        for line, row in enumerate(csv.reader(source), start=1):
            if not is_skipped(row):
                program.append(parse_row(row, line))
    return program
