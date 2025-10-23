from typing import Iterator
from typing import Tuple


def find_position(instructions: Iterator[Tuple[str, int]]) -> Tuple[int, int]:
    horizontal, depth = 0, 0

    for instruction in instructions:
        if instruction[0] == "forward":
            horizontal += instruction[1]
        elif instruction[0] == "up":
            depth -= instruction[1]
        elif instruction[0] == "down":
            depth += instruction[1]
    return horizontal, depth


def find_position_with_aim(instructions: Iterator[Tuple[str, int]]) -> Tuple[int, int]:
    horizontal, depth, aim = 0, 0, 0
    for instruction in instructions:
        if instruction[0] == "forward":
            horizontal += instruction[1]
            depth += instruction[1] * aim
        elif instruction[0] == "up":
            aim -= instruction[1]
        elif instruction[0] == "down":
            aim += instruction[1]
    return horizontal, depth


def main():
    with open("day02.txt") as file:
        inp = [line.strip().split(" ") for line in file.readlines()]
        instructions = ((instruction[0], int(instruction[1])) for instruction in inp)

    def part_1():
        horizontal, depth = find_position(instructions)
        return horizontal * depth

    def part_2():
        horizontal, depth = find_position_with_aim(instructions)
        return horizontal * depth

    instructions = ((instruction[0], int(instruction[1])) for instruction in inp)
    print(f"Part 1 : {part_1()}")

    instructions = ((instruction[0], int(instruction[1])) for instruction in inp)
    print(f"Part 2 : {part_2()}")
    return


def tests():
    RAW = """forward 5
        down 5
        forward 8
        up 3
        down 8
        forward 2"""
    RAW_PARSED = [line.strip().split(" ") for line in RAW.split("\n")]

    RAW_GEN = ((instruction[0], int(instruction[1])) for instruction in RAW_PARSED)
    H, D = find_position(RAW_GEN)
    assert H * D == 150

    RAW_GEN = ((instruction[0], int(instruction[1])) for instruction in RAW_PARSED)
    H, D = find_position_with_aim(RAW_GEN)
    assert H * D == 900


if __name__ == "__main__":
    tests()
    main()
