import math

from aoc.days import BaseSolution


class Solution(BaseSolution):
    def usages(self, from_most_used=True) -> list[int]:
        # list of [entry ID] to [number of uses]
        most_used: list[tuple[int, int]] = []

        for line in self.input:
            entry_id = int(line)
            idx = next((x[0] for x in enumerate(most_used) if x[1][0] == entry_id), -1)
            if idx == -1:
                most_used.append((entry_id, 1))
            else:
                most_used[idx] = (entry_id, most_used[idx][1] + 1)

        # for part one we sort in descending number of uses, for part two we sort ascending
        most_used.sort(key=lambda x: x[1], reverse=from_most_used)
        return [x[0] for x in most_used]

    def part_one(self):
        most_used = self.usages(from_most_used=True)
        answer = math.prod(most_used[:3])
        return str(answer)

    def part_two(self):
        least_used = self.usages(from_most_used=False)
        answer = math.prod(least_used[:3])
        return str(answer)
