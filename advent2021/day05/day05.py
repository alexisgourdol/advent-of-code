from __future__ import annotations
from dataclasses import dataclass
from typing import Counter, List
from typing import Tuple
from collections import Counter


@dataclass
class Vent:
    x1: int
    y1: int
    x2: int
    y2: int

    @staticmethod
    def from_string(s) -> Vent:
        first, _, second = s.partition(" -> ")
        x1, y1 = first.split(",")
        x2, y2 = second.split(",")
        return Vent(int(x1), int(y1), int(x2), int(y2))


def vent_points(vent: Vent) -> List[Tuple[int, int]]:
    res = []
    if vent.x1 == vent.x2:
        for i in range(min(vent.y1, vent.y2), max(vent.y1, vent.y2) + 1):
            res.append((vent.x1, i))
    elif vent.y1 == vent.y2:
        for i in range(min(vent.x1, vent.x2), max(vent.x1, vent.x2) + 1):
            res.append((i, vent.y1))
    else:
        raise ValueError(
            f"Wrong vent: {vent.x1= } <> {vent.x2=} OR {vent.y1= } <> {vent.y2=}"
        )
    return res


def vent_points_2(vent: Vent) -> List[Tuple[int, int]]:
    res = []
    if vent.x1 == vent.x2:
        for i in range(min(vent.y1, vent.y2), max(vent.y1, vent.y2) + 1):
            res.append((vent.x1, i))
    elif vent.y1 == vent.y2:
        for i in range(min(vent.x1, vent.x2), max(vent.x1, vent.x2) + 1):
            res.append((i, vent.y1))
    # add condition for 45 degree angle
    elif abs(vent.x1 - vent.y2) == abs(vent.x2 - vent.y1):
        if vent.x1 == vent.y1:
            # (1,1) (3,3)
            for i in range(min(vent.x1, vent.x2), max(vent.x1, vent.x2) + 1):
                res.append((i, i))
        elif vent.x1 == vent.y2:
            # (9,7)  (7,9)
            x_max, x_min = max(vent.x1, vent.x2), min(vent.x1, vent.x2)
            y_max, y_min = max(vent.y1, vent.y2), min(vent.y1, vent.y2)
            x_range = range(x_min, x_max + 1)
            y_range = reversed(range(y_min, y_max + 1))
            for x, y in zip(x_range, y_range):
                # print("vent.x1 == vent.y2", (x, y))
                res.append((x, y))
        elif vent.x1 != vent.x2 != vent.y1 != vent.y2:
            # Vent(x1=914, y1=309, x2=289, y2=934)
            x_max, x_min = max(vent.x1, vent.x2), min(vent.x1, vent.x2)
            y_max, y_min = max(vent.y1, vent.y2), min(vent.y1, vent.y2)
            x_range = range(x_min, x_max + 1)
            y_range = reversed(range(y_min, y_max + 1))
            for x, y in zip(x_range, y_range):
                # print(" vent.x1 != vent.x2 != vent.y1 != vent.y2", (x, y))
                res.append((x, y))
        else:
            raise ValueError(f"Possible 45deg angle ?: {vent}")
    else:
        print(f"{abs(vent.x1 - vent.y2)=}  {abs(vent.x2 - vent.y1)=}")
        raise ValueError(
            f"""Wrong vent: {vent.x1= } <> {vent.x2=}
                         OR {vent.y1= } <> {vent.y2=}
                         OR {abs(vent.x1 - vent.y2)=} <> {abs(vent.x2 - vent.y1)=}"""
        )
    return res


def count_vents_per_point(vent_points_list: List[List[Tuple[int, int]]]) -> Counter:
    c = Counter()
    for points_list in vent_points_list:
        c.update(points_list)
    return c


def tests():
    RAW = """0,9 -> 5,9
        8,0 -> 0,8
        9,4 -> 3,4
        2,2 -> 2,1
        7,0 -> 7,4
        6,4 -> 2,0
        0,9 -> 2,9
        3,4 -> 1,4
        0,0 -> 8,8
        5,5 -> 8,2"""

    vents = [Vent.from_string(s) for s in RAW.splitlines()]

    # part 1
    hv_vents = [vent for vent in vents if vent.x1 == vent.x2 or vent.y1 == vent.y2]
    all_points_list = [vent_points(vent) for vent in hv_vents]
    counter = count_vents_per_point(all_points_list)

    assert len(vents) == 10
    assert len(hv_vents) == 6
    assert set(vent_points(Vent(x1=1, y1=1, x2=1, y2=3))) == set(
        [(1, 1), (1, 2), (1, 3)]
    )
    assert set(vent_points(Vent(x1=9, y1=7, x2=7, y2=7))) == set(
        [(9, 7), (8, 7), (7, 7)]
    )
    assert len({k: v for k, v in counter.items() if v > 1}) == 5

    # part 2
    hv_diag_vents = [
        vent
        for vent in vents
        if vent.x1 == vent.x2
        or vent.y1 == vent.y2
        or abs(vent.x1 - vent.y2) == abs(vent.x2 - vent.y1)
    ]
    all_points_list_2 = [vent_points_2(vent) for vent in hv_diag_vents]
    counter_2 = count_vents_per_point(all_points_list_2)
    assert len({k: v for k, v in counter_2.items() if v > 1}) == 12


def main():
    with open("day05.txt") as file:
        inp = file.read().strip().split("\n")
        vents = [Vent.from_string(s) for s in inp]

    def part_1(vents):
        hv_vents = [vent for vent in vents if vent.x1 == vent.x2 or vent.y1 == vent.y2]
        all_points_list = [vent_points(vent) for vent in hv_vents]
        counter = count_vents_per_point(all_points_list)
        return len({k: v for k, v in counter.items() if v > 1})

    def part_2(vents):
        hv_diag_vents = [
            vent
            for vent in vents
            if vent.x1 == vent.x2
            or vent.y1 == vent.y2
            or abs(vent.x1 - vent.y2) == abs(vent.x2 - vent.y1)
        ]
        all_points_list = [vent_points_2(vent) for vent in hv_diag_vents]
        counter = count_vents_per_point(all_points_list)
        return len({k: v for k, v in counter.items() if v > 1})

    print(f"Part 1 : {part_1(vents)}")
    print(f"Part 2 : {part_2(vents)}")
    return


if __name__ == "__main__":
    tests()
    main()
