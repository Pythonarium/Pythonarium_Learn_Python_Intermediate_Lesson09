"""Point 2: Types, choices, defaults & exit-safe validation."""

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Convert distances between kilometers and miles."
    )
    parser.add_argument(
        "--amount", type=float, required=True, help="Distance to convert"
    )
    parser.add_argument(
        "--unit",
        choices=["km", "mi"],
        default="km",
        help="Input unit (km or mi)",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    print(args)
    if args.unit == "km":
        converted = args.amount * 0.621371
        print(f"{args.amount:.2f} km = {converted:.2f} mi")
    else:
        converted = args.amount / 0.621371
        print(f"{args.amount:.2f} mi = {converted:.2f} km")


if __name__ == "__main__":
    main()
