def format_fields(instruction):
    return ", ".join(
        f"{name}={value}" for name, value in instruction.fields.items())
