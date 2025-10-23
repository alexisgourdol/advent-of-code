from __future__ import annotations
from typing import Tuple
from typing import List
import numpy as np

bool_init: List[List[int]] = [
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
]


def parse(input: str) -> Tuple[List[int], List[List[int]]]:
    block_grid = []
    grids = []

    for line in [l.strip().split() for l in input.split("\n")]:
        if len(line) == 1:
            numbers = [int(num) for num in line[0].split(",")]
        elif len(line) > 1:
            line = [int(s) for s in line]
            block_grid.append(line)
            if len(block_grid) == 5:
                grids.append(block_grid)
                block_grid = []
    return numbers, grids


def check_n(grid, bool_grid, number) -> List[List[int]]:
    # print(bool_grid)
    for i, row in enumerate(grid):
        for j, el in enumerate(row):
            # print(f"{row=} ==> {el=} <=>{number=}")
            if el == number:
                bool_grid[i][j] = 1
            # print(f"{bool_grid=}")
    return grid, bool_grid


def check_stop(bool_grid) -> bool:
    grid_width = len(bool_grid[0])
    check_cols = any([all([row[i] for row in bool_grid]) for i in range(grid_width)])
    check_rows = any(all(row) for row in bool_grid)
    print(f"{check_cols=},  {check_rows=}")
    return any([check_cols, check_rows])


def sum_unmarked(winning_grid, winning_bool_grid) -> int:
    grid_arr = np.array(winning_grid)
    mas_arr = np.logical_not(np.array(winning_bool_grid).astype(bool))
    return np.sum(grid_arr[mas_arr])


def run(numbers: List[int], grids: List[List[List[int]]]):
    grid_pairs = [(grid, bool_init) for grid in grids]
    state_tracking = []
    stop = False

    for number in numbers:
        if stop:
            break
        if len(state_tracking) < len(grid_pairs):
            # print(f"{number=} {len(state_tracking)=}  {len(grid_pairs)=}")
            for grid, bool_grid in grid_pairs:
                g, bg = check_n(grid, bool_grid, number)
                state_tracking.append((g, bg))
        else:
            for i, (grid, bool_grid) in enumerate(state_tracking):
                g, bg = check_n(grid, bool_grid, number)
                state_tracking[i] = (g, bg)
                if check_stop(state_tracking[i][1]):
                    stop = True
                    break
        total = sum_unmarked(*state_tracking[-1])

    return total, number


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

    assert n == [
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

    assert len(g) == 3
    assert g[0] == [
        [22, 13, 17, 11, 0],
        [8, 2, 23, 4, 24],
        [21, 9, 14, 16, 7],
        [6, 10, 3, 18, 5],
        [1, 12, 20, 15, 19],
    ]
    assert check_n(g[0], bool_init, n[0])[1] == [
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
    ]

    print(run(n, g))


def main():
    with open("day04.txt") as file:
        n, g = parse(file.read())

    def part_1(n, g):
        # 46536 too high
        return

    def part_2():
        pass

    print(f"Part 1 : {part_1(n, g)}")
    print(f"Part 2 : {part_2()}")


if __name__ == "__main__":
    tests()
    # main()
