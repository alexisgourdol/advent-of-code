from os import initgroups
from typing import List
from typing import Tuple
from typing import Deque
from collections import deque
from itertools import cycle

OP = ["(", "[", "{", "<"]
CL = [")", "]", "}", ">"]
op_to_cl = {"(": ")", "[": "]", "{": "}", "<": ">"}
cl_to_op = {v: k for k, v in op_to_cl.items()}
score_dict = {")": 3, "]": 57, "}": 1197, ">": 25137}


def remove_good_symbol_pairs(s: str, sub=False) -> List[str]:
    d = Deque()
    s_to_l = [c for c in s]

    stop = False
    # print("init", d, string_to_list, s_to_l)
    while not stop:
        for opening_symbol, closing_symbol in cycle(zip(OP, CL)):
            # print(opening_symbol, closing_symbol)
            check_list = s_to_l[:]
            for i, (cur, nex) in enumerate(zip(s_to_l, s_to_l[1:])):
                # print("".join(s_to_l))
                # print("".join(check_list))
                if cur == opening_symbol and nex == closing_symbol:
                    c = s_to_l.pop(i)
                    n = s_to_l.pop(i)
                    d.append((c, n))
                    if sub:
                        s_to_l.insert(i, "#")
                        s_to_l.insert(i, "#")
            if check_list == s_to_l:
                # expected, found = cur, nex
                stop = True
                break
    return s_to_l


def is_corrupted(chunks: List[str]):
    for i, (cur, nex) in enumerate(zip(chunks, chunks[1:])):
        if op_to_cl.get(cur) == nex:
            c = chunks.pop(i)
            n = chunks.pop(i)
    return True if len(chunks) == 1 else False


def first_illegal_character(invalid: List[str]) -> str:
    return [c for c in invalid if c in CL][0]


def compute_score() -> int:
    pass


with open("day10.txt") as f:
    lines = [line.strip() for line in f.readlines()]


def main():
    with open("day10.txt") as file:
        pass

    def part_1():
        return

    def part_2():
        return

    print(f"Part 1 : {part_1()}")

    print(f"Part 2 : {part_2()}")
    return


def tests():
    """
    [({(<(())[]>[[{[]{<()<>>
    [(()[<>])]({[<{<<[]>>(
    (((({<>}<{<{<>}{[]{[]{}
    {<[[]]>}<{[{[{[]{()[[[]
    <{([{{}}[<[[[<>{}]]]>[]]
    """

    RAW = """{([(<{}[<>[]}>{[]{[(<()>
[[<[([]))<([[{}[[()]]]
[{[{({}]{}}([{[{{{}}([]
[<(<(<(<{}))><([]([]()
<{([([[(<>()){}]>(<<{{
    [({(<(())[]>[[{[]{<()<>>
    [(()[<>])]({[<{<<[]>>(
    (((({<>}<{<{<>}{[]{[]{}
    {<[[]]>}<{[{[{[]{()[[[]
    <{([{{}}[<[[[<>{}]]]>[]]
"""

    PARSED = [line.strip() for line in RAW.strip().split("\n")]
    for line in PARSED:
        print("original line: \n", line)
        invalid = remove_good_symbol_pairs(line, sub=False)
        print("remove_good_symbol_pairs line: \n", "".join(invalid))
        # invalid = remove_good_symbol_pairs(line, sub=True)
        print("remove_good_symbol_pairs line: \n", "".join(invalid))
        print("corrupted?: \n", is_corrupted(invalid))
        print()
        # print(first_illegal_character(invalid))


if __name__ == "__main__":
    tests()
    main()
