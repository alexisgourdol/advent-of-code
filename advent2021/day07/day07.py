from typing import List
from statistics import median
from statistics import mean
from math import floor
from math import ceil


def compute(crabs: List[int]) -> int:
    med = int(median(crabs))
    cost = [abs(pos - med) for pos in crabs]
    return sum(cost)


def find_range(crabs: List[int]):
    median_crabs = median(crabs)
    mean_crabs = mean(crabs)
    return (
        floor(min(median_crabs, mean_crabs)) - 1,
        ceil(max(median_crabs, mean_crabs) + 1),
    )


def cost_for_crab(_from: int, _to: int) -> int:
    dist = abs(_from - _to)
    total = 0
    for i in range(dist + 1):
        total += i
    return total


def cost(crab_list: List[int], target=5) -> int:
    return sum(list(map(lambda x: cost_for_crab(x, target), crab_list)))


def compute_2(crab_list: List[int]) -> int:
    lo, hi = find_range(crab_list)
    min = 106304237  # tried to submit this value and it was too high, hence this init
    for target in range(lo, hi):
        new = cost(crab_list, target)
        if new < min:
            min = new
    return min


def tests():
    RAW = [16, 1, 2, 0, 4, 2, 7, 1, 2, 14]
    assert compute(RAW) == 37
    assert cost_for_crab(16, 5) == 66
    assert cost_for_crab(1, 5) == 10
    assert sum(list(map(lambda x: cost_for_crab(x, 5), RAW))) == 168
    assert compute_2(RAW) == 168


def main():
    with open("day07.txt") as file:
        inp = file.read().strip()
    inp = [int(c) for c in inp.split(",")]

    def part_1(inp: List[int]):
        return compute(inp)

    def part_2(inp: List[int]):
        return compute_2(inp)

    print(f"Part 1 : {part_1(inp)}")
    print(f"Part 2 : {part_2(inp)}")
    return


if __name__ == "__main__":
    tests()
    main()
