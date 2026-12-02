# sam's advent of code solutions

## running

run a day's solution with `./main.py <day>`, like `./main.py 1`.
this expects an input file in `input/`, like `input/day1.txt`.  
if the solution is incomplete, only the first part is run.

## adding new solutions

create a file named `day<n>.py` in `aoc/days/`.
the file needs a `Solution` class inheriting from `aoc.days.BaseSolution`.  
the input file is available as a list of strings as `self.input` (each line is one string).

```py
from typing import override

from aoc.days import BaseSolution

class Solution(BaseSolution):
    # optional: if both days use the same processed input, define a process() method
    @override
    def process(self):
        ...

    @override
    def part_one(self) -> str:
        ...

    @override
    def part_two(self) -> str:
        ...
```
