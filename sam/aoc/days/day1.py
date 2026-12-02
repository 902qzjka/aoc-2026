import math
from typing import override

from aoc.days import BaseSolution


class Solution(BaseSolution):
    @override
    def process(self):
        most_used: dict[int, int] = {}
        for line in self.input:
            entry_id = int(line)
            most_used[entry_id] = most_used.get(entry_id, 0) + 1

        # iter(dict) is a shortcut for iter(dict.keys())
        self.usages = sorted(most_used, key=lambda id: most_used[id], reverse=True)

    @override
    def part_one(self):
        answer = math.prod(self.usages[:3])
        return str(answer)

    @override
    def part_two(self):
        answer = math.prod(self.usages[-3:])
        return str(answer)
