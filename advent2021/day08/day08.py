from __future__ import annotations
from typing import List
from typing import Tuple
from collections import Counter
from dataclasses import dataclass


@dataclass
class POPair:
    patterns: Tuple(str)
    outputs: Tuple(str)

    @staticmethod
    def parse(s) -> POPair:
        raw_patterns, raw_outputs = s.split(" | ")
        return POPair(tuple(raw_patterns.split()), tuple(raw_outputs.split()))


def main():
    with open("day08.txt") as file:
        lines = file.read().strip().splitlines()
    inp = [POPair.parse(line) for line in lines]

    def part_1(inp: List[POPair]):
        """
        1 => 2 segments
        4 => 4 segments
        7 => 3 segments
        8 => 7 segments
        """
        c = Counter([len(output) for pair in inp for output in pair.outputs])
        return c[2] + c[4] + c[3] + c[7]

    def part_2():
        return

    print(f"Part 1 : {part_1(inp)}")

    print(f"Part 2 : {part_2()}")
    return


def tests():
    RAW = """be cfbegad cbdgef fgaecd cgeb fdcge agebfd fecdb fabcd edb | fdgacbe cefdb cefbgd gcbe
        edbfga begcd cbg gc gcadebf fbgde acbgfd abcde gfcbed gfec | fcgedb cgb dgebacf gc
        fgaebd cg bdaec gdafb agbcfd gdcbef bgcad gfac gcb cdgabef | cg cg fdcagb cbg
        fbegcd cbd adcefb dageb afcb bc aefdc ecdab fgdeca fcdbega | efabcd cedba gadfec cb
        aecbfdg fbg gf bafeg dbefa fcge gcbea fcaegb dgceab fcbdga | gecf egdcabf bgf bfgea
        fgeab ca afcebg bdacfeg cfaedg gcfdb baec bfadeg bafgc acf | gebdcfa ecba ca fadegcb
        dbcfg fgd bdegcaf fgec aegbdf ecdfab fbedc dacgb gdcebf gf | cefg dcbef fcge gbcadfe
        bdfegc cbegaf gecbf dfcage bdacg ed bedf ced adcbefg gebcd | ed bcgafe cdgba cbgef
        egadfb cdbfeg cegd fecab cgb gbdefca cg fgcdab egfdb bfceg | gbdfcae bgc cg cgb
        gcafb gcf dcaebfg ecagb gf abcdeg gaef cafbge fdbac fegbdc | fgae cfgab fg bagce"""

    assert [POPair.parse(line) for line in RAW.strip().split("\n")][0].patterns == (
        "be",
        "cfbegad",
        "cbdgef",
        "fgaecd",
        "cgeb",
        "fdcge",
        "agebfd",
        "fecdb",
        "fabcd",
        "edb",
    )
    assert [POPair.parse(line) for line in RAW.strip().split("\n")][0].outputs == (
        "fdgacbe",
        "cefdb",
        "cefbgd",
        "gcbe",
    )


if __name__ == "__main__":
    tests()
    main()
