from __future__ import annotations
from typing import NamedTuple
from typing import Tuple
from typing import List
from typing import Deque
from collections import deque
from dataclasses import dataclass
import numpy as np


marked_init: Tuple[List[int]] = (
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
)


class Grid:
    def __init__(self, grid: List[List[int]], marked=marked_init):
        self.grid = grid
        self.marked = marked

    @staticmethod
    def from_lists(list_of_list):
        return Grid(list_of_list)


@dataclass
class Numbers:
    """useless class, just for practice"""

    to_be_called: Deque
    called: Deque

    @staticmethod
    def from_string(s):
        return Numbers(deque([int(c) for c in s.split(",")]), deque([]))

    def pick_one(self) -> int:
        picked = self.to_be_called.popleft()
        self.called.append(picked)
        return picked


def parse(input: str) -> Tuple[Numbers, List[Grid]]:
    block_grid = []
    grids = []

    for line in [l.strip().split() for l in input.split("\n")]:
        if len(line) == 1:
            numbers = Numbers.from_string(line[0])
        elif len(line) > 1:
            line = [int(s) for s in line]
            block_grid.append(line)
            if len(block_grid) == 5:
                grids.append(Grid.from_lists(block_grid))
                block_grid = []

    return numbers, grids


def check_n(original_grid, number) -> Grid:
    new_marked = original_grid.marked
    for i, row in enumerate(original_grid.grid):
        for j, el in enumerate(row):
            if el == number:
                new_marked[i][j] = 1
    return Grid(original_grid.grid, new_marked)


def check_stop(grid: Grid) -> bool:
    grid_width = len(grid.marked[0])
    check_cols = any([all([row[i] for row in grid.marked]) for i in range(grid_width)])
    check_rows = any(all(row) for row in grid.marked)
    print(f"{check_cols=},  {check_rows=}")
    return any([check_cols, check_rows])


def run(n: Numbers, g: List[Grid]):
    for _ in range(len(n.to_be_called)):
        number = n.pick_one()
        for selected_grid in g:

            # print("number", number, "selected grid: ", selected_grid.marked)
            # print()
            checked_grid = check_n(selected_grid, number)
            if check_stop(checked_grid):
                print(n.called)
                print("winning grid:", checked_grid.grid)
                print("winning mask:", checked_grid.marked)
                return checked_grid, number


def sum_unmarked(winning_grid: Grid) -> int:
    grid_arr = np.array(winning_grid.grid)
    mas_arr = np.logical_not(np.array(winning_grid.marked).astype(bool))
    return np.sum(grid_arr[mas_arr])


def main():
    with open("day04.txt") as file:
        n, g = parse(file.read())

    def part_1(n, g):
        # 46536 too high
        winner, last_called = run(n, g)
        return sum_unmarked(winner) * last_called

    def part_2():
        pass

    print(f"Part 1 : {part_1(n, g)}")
    print(f"Part 2 : {part_2()}")


def tests():
    RAW = """7,4,9,5,11,17,23,2,0,14,21,24,10,16,13,6,15,25,12,22,18,20,8,19,3,26,1

        22 13 17 11  0
        8  2 23  4 24
        21  9 14 16  7
        6 10  3 18  5
        1 12 20 15 19

        3 15  0  2 22
        9 18 13 17  5
        19  8  7 25 23
        20 11 10 24  4
        14 21 16 12  6

        14 21 17 24  4
        10 16 15  9 19
        18  8 23 26 20
        22 11 13  6  5
        2  0 12  3  7"""

    n, g = parse(RAW)

    assert n == Numbers(
        to_be_called=deque(
            [
                7,
                4,
                9,
                5,
                11,
                17,
                23,
                2,
                0,
                14,
                21,
                24,
                10,
                16,
                13,
                6,
                15,
                25,
                12,
                22,
                18,
                20,
                8,
                19,
                3,
                26,
                1,
            ]
        ),
        called=deque([]),
    )
    assert len(g) == 3
    assert g[0].grid == [
        [22, 13, 17, 11, 0],
        [8, 2, 23, 4, 24],
        [21, 9, 14, 16, 7],
        [6, 10, 3, 18, 5],
        [1, 12, 20, 15, 19],
    ]
    """first_pick = n.pick_one()
    assert first_pick == 7
    assert check_n(g[0], first_pick).marked == (
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
    )"""

    print(g[0].marked)
    checked_grid, number = run(n, g)
    # print(sum_unmarked(checked_grid))
    # print("=== test result ===", sum_unmarked(checked_grid) * number)


if __name__ == "__main__":
    tests()
    # main()
