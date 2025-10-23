from typing import Tuple
from typing import Iterable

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

XY = Tuple[int, int]


class Grid:
    def __init__(self, grid: Iterable[Iterable[str]]):
        self.grid = [[int(x) for x in row] for row in grid]
        self.nr = len(self.grid)
        self.nc = len(self.grid[0])

    def neighbours(self, x: int, y: int) -> Iterable[XY]:
        for i in range(x - 1, x + 2):
            for j in range(y - 1, y + 2):
                if 0 <= i < self.nr and 0 <= j < self.nc and (i, j) != (x, y):
                    yield i, j

    def step(self) -> int:
        "returns the number of flashes"
        for i in range(self.nr):
            for j in range(self.nc):
                self.grid[i][j] += 1

        flashed = set()

        while True:
            need_to_flash = [
                (i, j)
                for i in range(self.nr)
                for j in range(self.nc)
                if self.grid[i][j] > 9 and (i, j) not in flashed
            ]

            if not need_to_flash:
                break

            for i, j in need_to_flash:
                flashed.add((i, j))

                # increment all the neighbours
                for ii, jj in self.neighbours(i, j):
                    self.grid[ii][jj] += 1

        # Set all flashed cells to 0
        for i, j in flashed:
            self.grid[i][j] = 0

        return len(flashed)

    def steps_to_all_flash(self) -> int:
        # naive approach below, jgrus used itertools.count
        # and checked for len(flashed) == self.nr * self.nc
        steps = 0
        while True:
            self.step()
            steps += 1
            if any(sum(row) for row in self.grid) == False:
                break
        return steps


GRID = Grid(RAW.strip().splitlines())
assert sum(GRID.step() for _ in range(10)) == 204

GRID = Grid(RAW.strip().splitlines())
assert sum(GRID.step() for _ in range(100)) == 1656

GRID = Grid(RAW.strip().splitlines())
assert GRID.steps_to_all_flash() == 195

if __name__ == "__main__":
    raw = open("day11.txt").read()
    grid = Grid(raw.splitlines())
    print(sum(grid.step() for _ in range(100)))

    grid = Grid(raw.splitlines())
    print(grid.steps_to_all_flash())
