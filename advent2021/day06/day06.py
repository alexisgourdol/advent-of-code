from typing import List
from typing import Tuple

"""
each lanternfish creates a new lanternfish once every 7 days.
model each fish as a single number that represents the number of days until it creates a new lanternfish.

So, suppose you have a lanternfish with an internal timer value of 3:

After one day, its internal timer would become 2.
After another day, its internal timer would become 1.
After another day, its internal timer would become 0.
After another day, its internal timer would reset to 6, and it would create a new lanternfish with an internal timer of 8.
After another day, the first lanternfish would have an internal timer of 5, and the second lanternfish would have an internal timer of 7.

How many lanternfish would there be after 80 days?
"""


def parse(s) -> List[int]:
    return [int(text) for text in s.strip().split(",")]


def step(fishes: List[int]) -> List[int]:
    new_fishes = fishes[:]
    for idx, f in enumerate(fishes):
        if f > 0:
            new_fishes[idx] -= 1
        elif f == 0:
            new_fishes[idx] = 6
            new_fishes.append(8)
    return new_fishes


def step_2(fish: int) -> int:
    if fish > 0:
        return fish - 1
    elif fish == 0:
        return 6
    else:
        raise ValueError(f"invalid value : {fish}")


def fish_list(lst: List[int], number):
    if number == 0:
        return lst.append(8)
    else:
        return lst


def fish_count(fishes: List[int]) -> int:
    return len(fishes)


def main():
    with open("day06.txt") as file:
        inp = parse(file.read().strip())
    # print("inital num of fishes", len(inp))

    def part_1(inp):
        start = True
        for _ in range(80):
            if start:
                new_fishes = step(inp)
                start = False
            else:
                new_fishes = step(new_fishes)
        # print("final num of fishes", len(new_fishes))

        return new_fishes

    def part_2(inp):
        start = True
        for _ in range(80):
            if start:
                new_fishes = map(step_2, inp)
                start = False
            else:
                new_fishes = map(step_2, new_fishes)
        return new_fishes

    # print(f"Part 1 : {len(part_1(inp))}")

    print(f"Part 2 : {len(list(part_2(inp)))}")
    return


def tests():
    RAW = """3,4,3,1,2"""

    assert parse(RAW) == [3, 4, 3, 1, 2]
    assert step([3, 4, 3, 1, 2]) == [2, 3, 2, 0, 1]
    assert step([2, 3, 2, 0, 1]) == [1, 2, 1, 6, 0, 8]

    """
    Initial state: 3,4,3,1,2
    After  1 day:  2,3,2,0,1
    After  2 days: 1,2,1,6,0,8
    After  3 days: 0,1,0,5,6,7,8 ..."""

    # assert fish_count(RAW) == 5934


if __name__ == "__main__":
    tests()
    main()
