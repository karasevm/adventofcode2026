import sys
from collections import defaultdict


def part1(input_list: list[str]) -> int:
    ids = defaultdict(int)
    for id in input_list:
        ids[id]+=1
    sorted_ids = {key: value for key, value in sorted(ids.items(), key=lambda item: item[1])}

    result = 1
    for key in list(sorted_ids.keys())[-3:]:
        result *= int(key)
    return result


def part2(input_list: list[str]) -> int:
    ids = defaultdict(int)
    for id in input_list:
        ids[id]+=1
    sorted_ids = {key: value for key, value in sorted(ids.items(), key=lambda item: item[1])}

    result = 1
    for key in list(sorted_ids.keys())[:3]:
        result *= int(key)
    return result


if __name__ == "__main__":
    try:
        with open(sys.argv[1], "r") as f:
            lines = f.readlines()
            f.close()
            lines = [line.rstrip() for line in lines]
            print(f"Part 1 answer: {part1(lines)} Part 2 answer: {part2(lines)}")
    
    except OSError:
        print("Error opening the file, try again")
        sys.exit(1)
