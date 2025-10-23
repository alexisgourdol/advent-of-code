from __future__ import annotations
from typing import List
from typing import NamedTuple
from typing import Optional


class Position(NamedTuple):
    x: int
    y: int


class Adjacents(NamedTuple):
    up: Optional[Position]
    up_right: Optional[Position]
    right: Optional[Position]
    down_right: Optional[Position]
    down: Optional[Position]
    down_left: Optional[Position]
    left: Optional[Position]
    up_left: Optional[Position]

    @staticmethod
    def from_grid(grid: List[List[int]]) -> Adjacents:
        # clockwise init
        up, up_right, right, down_right = None, None, None, None
        down, down_left, left, up_left = None, None, None, None

        for i, row in enumerate(grid):
            for j, col in enumerate(row):
                # check adjacent octo
                if 0 < i < 9 and 0 < j < 9:
                    # not in borders
                    up = Position(i - 1, j)
                    up_right = Position(i - 1, j + 1)
                    right = Position(i, j + 1)
                    down_right = Position(i + 1, j + 1)
                    down = Position(i + 1, j)
                    down_left = Position(i + 1, j - 1)
                    left = Position(i, j - 1)
                    up_left = Position(i - 1, j - 1)
                if i == 0 and 0 < j < 9:
                    pass


def parse(raw: str) -> List[List[int]]:
    return [[int(c) for c in line.strip()] for line in raw.splitlines()]


def plus_one(grid: List[List[int]]) -> List[List[int]]:
    for i, row in enumerate(grid):
        for j, col in enumerate(row):
            grid[i][j] += 1
    return grid


def get_adjacents(point: Position) -> List[Position]:
    positions = []
    up = Position(point.x - 1, point.y)
    positions.append(up)
    up_right = Position(point.x - 1, point.y + 1)
    positions.append(up_right)
    right = Position(point.x, point.y + 1)
    positions.append(right)
    down_right = Position(point.x + 1, point.y + 1)
    positions.append(down_right)
    down = Position(point.x + 1, point.y)
    positions.append(down)
    down_left = Position(point.x + 1, point.y - 1)
    positions.append(down_left)
    left = Position(point.x, point.y - 1)
    positions.append(left)
    up_left = Position(point.x - 1, point.y - 1)
    positions.append(up_left)
    positions = [pos for pos in positions if 0 <= pos.x <= 9]
    return [pos for pos in positions if 0 <= pos.y <= 9]


def flash_one(grid: List[List[int]]) -> List[List[int]]:
    for i, row in enumerate(grid):
        for j, col in enumerate(row):
            if grid[i][j] == 9:
                adjacents = get_adjacents(Position(i, j))
                for adj in adjacents:
                    grid[adj.x][adj.y] += 1
                grid[i][j] = 0
                break


def flash_all(grid: List[List[int]]) -> List[List[int]]:
    original = grid[:]
    stop = False
    while not stop:
        new = flash_one(original)
        if new == original:
            stop = True
    return new


def tests():
    RAW = """5483143223
        2745854711
        5264556173
        6141336146
        6357385478
        4167524645
        2176841721
        6882881134
        4846848554
        5283751526"""

    ONE = """6594254334
        3856965822
        6375667284
        7252447257
        7468496589
        5278635756
        3287952832
        7993992245
        5957959665
        6394862637"""

    TWO = """8807476555
        5089087054
        8597889608
        8485769600
        8700908800
        6600088989
        6800005943
        0000007456
        9000000876
        8700006848"""

    THREE = """0050900866
        8500800575
        9900000039
        9700000041
        9935080063
        7712300000
        7911250009
        2211130000
        0421125000
        0021119000"""

    FOUR = """2263031977
        0923031697
        0032221150
        0041111163
        0076191174
        0053411122
        0042361120
        5532241122
        1532247211
        1132230211"""

    FIVE = """4484144000
        2044144000
        2253333493
        1152333274
        1187303285
        1164633233
        1153472231
        6643352233
        2643358322
        2243341322"""

    SIX = """5595255111
        3155255222
        3364444605
        2263444496
        2298414396
        2275744344
        2264583342
        7754463344
        3754469433
        3354452433"""

    SEVEN = """6707366222
        4377366333
        4475555827
        3496655709
        3500625609
        3509955566
        3486694453
        8865585555
        4865580644
        4465574644"""

    EIGHT = """7818477333
        5488477444
        5697666949
        4608766830
        4734946730
        4740097688
        6900007564
        0000009666
        8000004755
        6800007755"""

    NINE = """9060000644
        7800000976
        6900000080
        5840000082
        5858000093
        6962400000
        8021250009
        2221130009
        9111128097
        7911119976"""

    TEN = """0481112976
        0031112009
        0041112504
        0081111406
        0099111306
        0093511233
        0442361130
        5532252350
        0532250600
        0032240000"""

    assert plus_one(parse(RAW)) == parse(ONE)
    import ipdb

    ipdb.set_trace()
    one = parse(ONE)
    pl_one = plus_one(one[:])
    flash_all(pl_one)


def main():
    with open("day11.txt") as file:
        pass

    def part_1():
        return

    def part_2():
        return

    print(f"Part 1 : {part_1()}")

    print(f"Part 2 : {part_2()}")
    return


if __name__ == "__main__":
    tests()
    main()
