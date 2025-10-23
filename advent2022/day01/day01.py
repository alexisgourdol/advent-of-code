RAW = """1000
2000
3000

4000

5000
6000

7000
8000
9000

10000"""

inp = RAW.split("\n\n")
inp_el = [el.split() for el in inp]

tmp = [int(sub) for el in inp_el for sub in el]
print(tmp)


def main():
    with open("day01.txt") as file:
        inp = file.split("\n\n")

    def part_1(input_list: List[int]) -> int:

        return

    def part_2(input_list: List[int]) -> int:
        return
