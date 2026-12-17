def format_fields(instruction):
    return ", ".join(
        f"{name}={value}" for name, value in instruction.fields.items())


def format_bytes(data):
    return ", ".join(f"0x{byte:02X}" for byte in data)
