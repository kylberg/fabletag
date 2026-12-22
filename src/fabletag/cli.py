"""Command line interface."""

from __future__ import annotations

import argparse
import sys

from .core import THEMES, generate


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="fabletag", description="Generate a petname and matching SVG avatar.")
    parser.add_argument("--seed", help="seed string; omit for a random tag")
    parser.add_argument("--theme", choices=THEMES, default="auto")
    parser.add_argument("--words", type=int, choices=(1, 2, 3), default=3, help="number of words in the name")
    parser.add_argument("-o", "--output", help="write the SVG to this file instead of stdout")
    parser.add_argument("--name", action="store_true", help="print only the name")
    parser.add_argument("--data-uri", action="store_true", help="print a data: URI instead of raw SVG")
    args = parser.parse_args(argv)

    tag = generate(args.seed, theme=args.theme, words=args.words)
    if args.output:
        tag.save(args.output)
        print(f"{tag.name} -> {args.output}", file=sys.stderr if args.name or args.data_uri else sys.stdout)
    if args.name:
        print(tag.name)
    elif args.data_uri:
        print(tag.to_data_uri())
    elif not args.output:
        print(tag.to_svg())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
