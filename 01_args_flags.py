"""Point 1: Positional args, optional flags & auto --help."""

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Print a friendly greeting from the command line."
    )
    parser.add_argument("name", help="Name of the person to greet")
    parser.add_argument("--greeting", default="Hello", help="Greeting word")
    parser.add_argument(
        "-u", "--upper", action="store_true", help="Print in uppercase"
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    print(args)
    message = f"{args.greeting}, {args.name}!"
    if args.upper:
        message = message.upper()
    print(message)


if __name__ == "__main__":
    main()
