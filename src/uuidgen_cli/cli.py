"""Command-line entry point for uuidgen-cli."""
from __future__ import annotations

import sys

from .core import SUPPORTED_VERSIONS, format_uuid, generate_uuids


def build_parser():
    import argparse

    parser = argparse.ArgumentParser(
        prog="uuidgen-cli",
        description="Generate UUIDs from the command line.",
    )
    parser.add_argument("--count", type=int, default=1, help="Number of UUIDs to generate (default: 1)")
    parser.add_argument(
        "--version",
        type=int,
        choices=SUPPORTED_VERSIONS,
        default=4,
        help="UUID version to generate: 1 (time-based) or 4 (random) (default: 4)",
    )
    parser.add_argument("--upper", action="store_true", help="Print UUIDs in uppercase")
    parser.add_argument("--no-dashes", action="store_true", help="Strip hyphens from the output")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.count < 1:
        print("uuidgen-cli: error: --count must be at least 1", file=sys.stderr)
        return 2

    values = generate_uuids(count=args.count, version=args.version)
    for value in values:
        print(format_uuid(value, upper=args.upper, no_dashes=args.no_dashes))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
