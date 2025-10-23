from __future__ import annotations
from dataclasses import dataclass
from collections import defaultdict
from typing import List
from typing import Tuple


def is_big(cave: str) -> bool:
    return cave.isupper()


class Caves:
    def __init__(self, pairs: List[Tuple[str, str]]) -> None:
        self.caves = defaultdict(list)
        for cave1, cave2 in pairs:
            self.caves[cave1].append(cave2)
            self.caves[cave2].append(cave1)

    @staticmethod
    def parse(raw: str) -> Caves:
        pairs = []
        for line in raw.splitlines():
            cave1, cave2 = line.split("-")
            pairs.append((cave1, cave2))
        return Caves(pairs)

    def find_all_paths(self) -> List[List[str]]:
        paths = []

        frontier = [["start"]]

        while frontier:
            path = frontier.pop()
            cave = path[-1]

            if cave == "end":
                paths.append(path)
            else:
                for next_cave in self.caves[cave]:
                    if next_cave not in path or is_big(next_cave):
                        frontier.append(path + [next_cave])
        return paths


def tests():

    RAW_1 = """start-A
start-b
A-c
A-b
b-d
A-end
b-end"""

    CAVES_1 = Caves.parse(RAW_1)
    AP_1 = CAVES_1.find_all_paths()
    assert len(AP_1) == 10

    RAW_2 = """dc-end
HN-start
start-kj
dc-start
dc-HN
LN-dc
HN-end
kj-sa
kj-HN
kj-dc"""

    CAVES_2 = Caves.parse(RAW_2)
    AP_2 = CAVES_2.find_all_paths()
    assert len(AP_2) == 19

    RAW_3 = """fs-end
he-DX
fs-he
start-DX
pj-DX
end-zg
zg-sl
zg-pj
pj-he
RW-he
fs-DX
pj-RW
zg-RW
start-pj
he-WI
zg-he
pj-fs
start-RW"""

    CAVES_3 = Caves.parse(RAW_3)
    AP_3 = CAVES_3.find_all_paths()
    assert len(AP_3) == 226


def main():
    with open("day12.txt") as file:
        raw = file.read()

    def part_1(inp):
        caves = Caves.parse(inp)
        return len(caves.find_all_paths())

    def part_2():
        return

    print(f"Part 1 : {part_1(raw)}")

    print(f"Part 2 : {part_2()}")
    return


if __name__ == "__main__":
    tests()
    main()
