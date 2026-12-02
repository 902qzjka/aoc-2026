import importlib
import os
from collections.abc import Callable
from datetime import timedelta
from time import perf_counter
from typing import Protocol, Self


class BaseSolution(Protocol):
    input: list[str]

    def __init__(self, n: int):
        with open(self._input_path(n), "r") as f:
            self.input = [s.strip() for s in f]

    def process(self) -> None:
        raise NotImplementedError()

    def part_one(self) -> str:
        raise NotImplementedError()

    def part_two(self) -> str:
        raise NotImplementedError()

    def execute(self):
        try:
            start = perf_counter()
            self.process()
            end = perf_counter()
            ms = timedelta(seconds=end - start).total_seconds() * 1000
            print(f"Processed data in {ms}ms")
        except NotImplementedError:
            pass

        try:
            res, ms = self._time(self.part_one)
            print(f"Part one (in {ms}ms): {res}", res, ms)
        except NotImplementedError:
            print("= Part one not implemented")

        try:
            res, ms = self._time(self.part_two)
            print(f"Part two (in {ms}ms): {res}", res, ms)
        except NotImplementedError:
            print("= Part two not implemented")

    @staticmethod
    def _input_path(n: int) -> str:
        return os.path.join(os.getcwd(), "input", f"day{n}.txt")

    @staticmethod
    def _time(fn: Callable[..., str]) -> tuple[str, float]:
        start = perf_counter()
        res = fn()
        end = perf_counter()
        ms = round(timedelta(seconds=end - start).total_seconds() * 1000, 3)
        return (res, ms)

    @classmethod
    def load(cls, n: int) -> Self:
        module = importlib.import_module(f"aoc.days.day{n}")
        return module.Solution(n)
