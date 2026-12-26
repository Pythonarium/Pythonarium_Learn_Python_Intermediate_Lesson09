"""Point 3: Subcommands with add_subparsers & set_defaults."""

import argparse


def handle_add(args: argparse.Namespace) -> None:
    print(f"Added task: {args.title!r} [priority={args.priority}]")


def handle_status(args: argparse.Namespace) -> None:
    print("Status: 3 open tasks, 1 completed")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Mini task CLI.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_cmd = subparsers.add_parser("add", help="Add a new task")
    add_cmd.add_argument("title", help="Task title")
    add_cmd.add_argument(
        "--priority", choices=["high", "low"], default="low"
    )
    add_cmd.set_defaults(func=handle_add)

    status_cmd = subparsers.add_parser("status", help="Show task summary")
    status_cmd.set_defaults(func=handle_status)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
