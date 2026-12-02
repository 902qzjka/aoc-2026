import importlib
import os
from typing import Protocol, Self


class BaseSolution(Protocol):
    input: list[str]

    def __init__(self, n: int):
        with open(self._input_path(n), "r") as f:
            self.input = [s.strip() for s in f]

    def process(self) -> None: ...
    def part_one(self) -> str: ...
    def part_two(self) -> str: ...

    def execute(self):
        try:
            self.process()
        except NotImplementedError:
            pass

        res = self.part_one()
        print("=== Part one\n", res, "\n", sep="")
        try:
            res = self.part_two()
            print("=== Part two\n", res, "\n", sep="")
        except NotImplementedError:
            print("=== Part two not implemented")

    @staticmethod
    def _input_path(n: int) -> str:
        return os.path.join(os.getcwd(), "input", f"day{n}.txt")

    @classmethod
    def load(cls, n: int) -> Self:
        module = importlib.import_module(f"aoc.days.day{n}")
        return module.Solution(n)
