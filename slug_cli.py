"""Read lines from stdin and print their slugs."""

import argparse
import sys

from utils_slugify import slugify


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--count",
        action="store_true",
        help="print the number of input lines after their slugs",
    )
    args = parser.parse_args()

    line_count = 0
    for line in sys.stdin:
        print(slugify(line))
        line_count += 1

    if args.count:
        print(f"Count: {line_count}")


if __name__ == "__main__":
    main()
