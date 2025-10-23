import numpy as np
from typing import Tuple
from typing import Sequence
from numpy.lib.arraysetops import isin
from scipy.stats import mode
from collections import Counter


def parse(text: str) -> np.array:
    lines = text.strip().split("\n")
    lines = [line.strip() for line in lines]
    lines = [[int(c) for c in line] for line in lines]
    return np.array(lines)


def gamma_epsilon(arr: np.array) -> Tuple[int, int]:
    """Note for part2 : mode from scipy doen't return multiple modes, only the smallest value ..."""
    gamma_list = mode(arr, axis=0)
    gamma_bin = np.concatenate(gamma_list.mode)

    gamma_str = "".join(gamma_bin.astype(str).tolist())
    epsilon_str = "".join(["1" if i == "0" else "0" for i in gamma_str])
    gamma = int(gamma_str, 2)
    epsilon = int(epsilon_str, 2)

    return (gamma, epsilon)


def most_common_bit(arr: np.array, mode: str, col: int = 0) -> Sequence:
    """Returns a Tuple for unique most frequent value, or a list with all of them"""
    c = Counter(arr[:, col])
    common_list = c.most_common()
    if len(common_list) > 1:
        # if there is multiple values int the list, check equality and mode
        if common_list[0][1] != common_list[1][1] and mode == "oxygen generator":
            return max(common_list, key=lambda t: t[1])
        elif common_list[0][1] != common_list[1][1] and mode == "CO2 scrubber":
            return min(common_list, key=lambda t: t[1])
        else:
            # if there are multiple modes, return  all values
            # => they'll be filtered in the filter function
            return common_list
    else:
        # otherwise return a list with only one tuple for the most / least common val
        return common_list


def filter(arr: np.array, keep: Sequence, mode: str, col: int = 0) -> np.array:
    """Returns filtered np.array based on digit count (keep) for a specific column (col),
    based on type of check (mode)"""
    if isinstance(keep, tuple):
        # (0, 508)
        keep = keep[0]
        return arr[np.where(arr[:, col] == keep)]
    if isinstance(keep, list):
        # process the equality case from `most_common_bit`
        # [(0, 508), (1, 508)]
        if mode == "oxygen generator":
            keep = 1
            return arr[np.where(arr[:, col] == keep)]
        if mode == "CO2 scrubber":
            keep = 0
            return arr[np.where(arr[:, col] == keep)]


def loop(arr: np.array, mode: str) -> int:
    for i in range(arr.shape[1]):
        k = most_common_bit(arr, mode, i)
        if arr.shape[0] == 1:
            break
        arr = filter(arr, k, mode, i)
    return int("".join([str(d) for d in arr[0].tolist()]), 2)


def tests():
    RAW = """00100
        11110
        10110
        10111
        10101
        01111
        00111
        11100
        10000
        11001
        00010
        01010"""

    RAW_ARR = parse(RAW)
    assert gamma_epsilon(RAW_ARR) == (22, 9)

    assert loop(RAW_ARR, "oxygen generator") == 23
    assert loop(RAW_ARR, "CO2 scrubber") == 10


def part_1(arr: np.array) -> int:
    g, e = gamma_epsilon(arr)
    return g * e


def part_2(arr: np.array) -> int:
    og, co2 = loop(arr, "oxygen generator"), loop(arr, "CO2 scrubber")
    return og * co2


def main():
    with open("day03.txt") as f:
        inp = f.read()
    arr = parse(inp)
    print(f"Part 1 : {part_1(arr)}")
    print(f"Part 2 : {part_2(arr)}")


if __name__ == "__main__":
    tests()
    main()
