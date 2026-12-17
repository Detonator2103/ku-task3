import argparse
import sys

from assembler import AssemblerError, assemble
from formatting import format_fields

EXIT_OK = 0
EXIT_ERROR = 1


def parse_args(argv):
    parser = argparse.ArgumentParser(description="Ассемблер УВМ")
    parser.add_argument("source", help="путь к исходному файлу (CSV)")
    parser.add_argument("output", help="путь к двоичному файлу-результату")
    parser.add_argument("--test", action="store_true",
                        help="режим тестирования")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    try:
        program = assemble(args.source)
    except (AssemblerError, OSError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return EXIT_ERROR
    if args.test:
        for instruction in program:
            print(format_fields(instruction))
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
