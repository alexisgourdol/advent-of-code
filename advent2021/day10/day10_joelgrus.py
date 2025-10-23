from typing import List
from typing import Tuple
from typing import Optional
from collections import Counter

SCORE_1 = {")": 3, "]": 57, "}": 1197, ">": 25137}
SCORE_2 = {")": 1, "]": 2, "}": 3, ">": 4}
OC = {"[": "]", "(": ")", "<": ">", "{": "}"}


def first_illegal_character(s: str) -> Optional[str]:
    stack = []
    for c in s:
        if c in OC:
            stack.append(c)
        else:
            if not stack or OC[stack.pop()] != c:
                return c
    return None


def score(lines: str) -> int:
    # would be best to do the parsing elsewhere
    # and score a line then apply/listcomp to all lines
    lines = lines.strip().split("\n")
    score = 0
    for line in lines:
        score += SCORE_1.get(first_illegal_character(line), 0)
    return score


def completion(s: str) -> List[str]:
    # make sure the string is oncopmplete and not invalid
    # refactoe : probably want to do that in a dedicated function
    assert first_illegal_character(s) is None

    stack = []
    for c in s:
        if c in OC:
            stack.append(c)
        else:
            # it's a closing char, let's assert this
            assert c == OC[stack.pop()]
    # reverse the stack, for each oppening char give me the matching closing char
    return [OC[c] for c in reversed(stack)]


def score_completion(completion: List[str]) -> int:
    score = 0
    for c in completion:
        score *= 5
        score += SCORE_2[c]
    return score


def midian_completion_score(lines: List[str]) -> int:
    completion_scores = [
        score_completion(completion(line))
        for line in lines
        if first_illegal_character(line) is None
    ]

    # assert there is an odd number of scores (why ?)
    assert len(completion_scores) % 2 == 1
    return sorted(completion_scores)[len(completion_scores) // 2]


def main():
    with open("day10.txt") as file:
        inp = file.read()

    def part_1(inp):
        return score(inp)

    def part_2(inp):
        lines = inp.split()
        return midian_completion_score(lines)

    print(f"Part 1 : {part_1(inp)}")

    print(f"Part 2 : {part_2(inp)}")
    return


def tests():
    RAW = """[({(<(())[]>[[{[]{<()<>>
[(()[<>])]({[<{<<[]>>(
{([(<{}[<>[]}>{[]{[(<()>
(((({<>}<{<{<>}{[]{[]{}
[[<[([]))<([[{}[[()]]]
[{[{({}]{}}([{[{{{}}([]
{<[[]]>}<{[{[{[]{()[[[]
[<(<(<(<{}))><([]([]()
<{([([[(<>()){}]>(<<{{
<{([{{}}[<[[[<>{}]]]>[]]"""

    assert score(RAW) == 26397


if __name__ == "__main__":
    tests()
    main()
