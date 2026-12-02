#!/usr/bin/env python3
import sys
import traceback
from datetime import timedelta
from time import perf_counter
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

    if sys.argv[1].lower() == "all":
        run_all()
        sys.exit()

    try:
        day = int(sys.argv[1], base=10)
    except ValueError:
        exit("Invalid argument, must be an integer")

    try:
        solution = BaseSolution.load(day)
    except ImportError as exc:
        exit(f"Could not import solution for day {day}", exc=exc)

    print(f"=== Day {day}")
    solution.execute()


def run_all():
    start = perf_counter()
    for day in range(1, 30):
        try:
            solution = BaseSolution.load(day)
            print(f"=== Day {day}")
            solution.execute()
        except ImportError:
            break

    end = perf_counter()
    td = timedelta(seconds=end - start).total_seconds()
    if td <= 1:
        print(f"=== Ran all solutions in {td * 1000}ms")
    else:
        print(f"=== Ran all solutions in {td}s")



if __name__ == "__main__":
    main()
