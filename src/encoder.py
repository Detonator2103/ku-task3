from isa import BYTE_ORDER, COMMANDS, OPCODE_NAME, OPCODE_SHIFT


def encode(instruction):
    command = COMMANDS[instruction.name]
    value = instruction.fields[OPCODE_NAME] << OPCODE_SHIFT
    for field in command.fields:
        value |= instruction.fields[field.name] << field.shift
    return value.to_bytes(command.size, BYTE_ORDER)


def encode_program(program):
    return b"".join(encode(instruction) for instruction in program)
