from typing import Literal, override

from aoc.days import BaseSolution

type Tree = Literal["#"]
type Ground = Literal["."]

TREE: Tree = "#"
GROUND: Ground = "."


class Solution(BaseSolution):
    x_size: int
    y_size: int
    map: dict[tuple[int, int], Tree | Ground]

    @override
    def process(self):
        self.y_size = len(self.input)
        self.x_size = len(self.input[0])

        self.map = {}
        for y, row in enumerate(self.input):
            for x, tile in enumerate(row):
                self.map[x, y] = TREE if tile == "#" else GROUND

    @override
    def part_one(self) -> str:
        total_squares = 0
        # walk the map. if there's a tree at [x, y],
        # check if it is the top-left origin of one or more squares of trees.
        for x in range(self.x_size):
            for y in range(self.y_size):
                if self.map[x, y] == TREE:
                    total_squares += self._num_squares_from_origin(x, y)

        return str(total_squares)

    def _num_squares_from_origin(self, initial_x: int, initial_y: int) -> int:
        """Check how many squares of trees can be made from the origin (initial_x, initial_y).
        Squares must be made up of four trees in... well, a square.
        """
        squares = 0
        for x in range(min(self.x_size, self.y_size) - max(initial_x, initial_y)):
            # 0 1
            # 2 3
            coords = [
                (initial_x, initial_y),  # 0
                (initial_x + x, initial_y),  # 1
                (initial_x, initial_y + x),  # 2
                (initial_x + x, initial_y + x),  # 3
            ]

            # check if all coordinates are unique (so we have a square with four trees)
            # and that all coordinates are actually trees
            if len(coords) == len(set(coords)) and all(
                self.map[c[0], c[1]] == TREE for c in coords
            ):
                squares += 1
        return squares
