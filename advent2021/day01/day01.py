from typing import List


def diff_two(lst: List[int]) -> List[int]:
    """[1, 10, 20, 100] ==> [9, 10, 80]"""
    return [y - x for x, y in zip(lst, lst[1:])]


def sliding_window_sum(lst: List[int]) -> List[int]:
    """[1, 10, 20, 100] ==> [31, 130]"""
    return [x + y + z for x, y, z in zip(lst, lst[1:], lst[2:])]


def depth_measurement_increases(lst: List[int]) -> int:
    """[31, 130, 10] ==> 1"""
    return sum([1 for diff in lst if diff > 0])


def main():
    with open("day01.txt") as file:
        inp = [int(c) for c in file.readlines()]

    def part_1(input_list: List[int]) -> int:
        diff_lst = diff_two(input_list)
        dmi = depth_measurement_increases(diff_lst)
        return dmi

    def part_2(input_list: List[int]) -> int:
        diff_3_sw = sliding_window_sum(input_list)
        dmi = depth_measurement_increases(diff_two(diff_3_sw))
        return dmi

    print(f"Part 1 : {part_1(inp)}")
    print(f"Part 2 : {part_2(inp)}")
    return


if __name__ == "__main__":
    RAW = [199, 200, 208, 210, 200, 207, 240, 269, 260, 263]
    assert sliding_window_sum(RAW) == [607, 618, 618, 617, 647, 716, 769, 792]
    assert depth_measurement_increases(diff_two(sliding_window_sum(RAW))) == 5

    main()
