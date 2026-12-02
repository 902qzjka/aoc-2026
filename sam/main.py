#!/usr/bin/env python3
import sys
import traceback
from typing import Never

from aoc import BaseSolution


def exit(msg: str, *, code: int = 1, exc: Exception | None = None) -> Never:
    print(f"{msg}. Usage: {sys.argv[0]} <day:int>")
    if exc:
        traceback.print_exc()
    sys.exit(code)


def main():
    if len(sys.argv) < 2:
        exit("Not enough arguments")
    if len(sys.argv) > 2:
        exit("Too many arguments")

    try:
        day = int(sys.argv[1], base=10)
    except ValueError:
        exit("Invalid argument, must be an integer")

    try:
        solution = BaseSolution.load(day)
    except ImportError as exc:
        exit(f"Could not import solution for day {day}", exc=exc)

    solution.execute()


if __name__ == "__main__":
    main()
