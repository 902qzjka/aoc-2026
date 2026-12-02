from typing import ClassVar, Literal, override

from aoc.days import BaseSolution

type Waypoint = Literal["r", "o", "y", "g", "b", "v"]


class Solution(BaseSolution):
    # i *could* use a lambda and modulo here, but this is easier to parse.
    _steps: ClassVar[dict[Waypoint, dict[Waypoint, int]]] = {
        "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
        "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
        "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
        "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
        "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
        "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
    }

    @override
    def process(self):
        self.data: list[Waypoint] = list(self.input[0])  # ty: ignore[invalid-assignment]

    @override
    def part_one(self) -> str:
        return self._exec(self.data)

    @override
    def part_two(self) -> str:
        # sort the program by longest->shortest step
        return self._exec(sorted(self.data, key="rvbgyo".index))

    @classmethod
    def _exec(cls, data: list[Waypoint]) -> str:
        current: Waypoint = "r"
        cursor = 0
        for w in data:
            cursor += cls._steps[current][w]
            current = w
        return str(cursor)
