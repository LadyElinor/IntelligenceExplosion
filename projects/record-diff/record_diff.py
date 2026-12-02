"""Show changed lines between two saved UTF-8 records."""

import argparse
from difflib import SequenceMatcher
from pathlib import Path


def read_lines(path):
    with path.open(encoding="utf-8-sig") as source:
        return [line.rstrip("\n") for line in source]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path, help="earlier text file")
    parser.add_argument("after", type=Path, help="later text file")
    args = parser.parse_args()

    try:
        before = read_lines(args.before)
        after = read_lines(args.after)
    except (OSError, UnicodeError) as error:
        parser.exit(2, f"{parser.prog}: {error}\n")

    matcher = SequenceMatcher(None, before, after, autojunk=False)
    for kind, old_start, old_end, new_start, new_end in matcher.get_opcodes():
        if kind == "equal":
            continue
        for line in before[old_start:old_end]:
            print(f"- {line}")
        for line in after[new_start:new_end]:
            print(f"+ {line}")


if __name__ == "__main__":
    main()
