import sys


def part1(input_string: str) -> int:
    result = 0
    wp_map = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    curr_pos = "r"
    for instruction in input_string:
        if curr_pos == instruction:
            result += 6
            curr_pos = instruction
            continue
        result += (wp_map[instruction] - wp_map[curr_pos] + 6) % 6
        curr_pos = instruction
    return result


def find_transition(start: str, letters: set[str]) -> tuple[int, str]:
    wp_map = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    transitions = []
    for target in letters:
        transitions.append(((wp_map[target] - wp_map[start] + 6) % 6, target))
    return max(transitions)


def part2(input_string: str) -> int:
    result = 0
    present_letters = set(input_string)
    curr_pos = "r"

    for _ in range(len(present_letters) - 1):
        transition_length, new_pos = find_transition(curr_pos, present_letters)
        result += transition_length
        curr_pos = new_pos

    result += (len(input_string) - len(present_letters) + 1) * 6
    return result


if __name__ == "__main__":
    try:
        with open(sys.argv[1], "r") as f:
            lines = f.readlines()
            f.close()
            lines = [line.rstrip() for line in lines]
            print(f"Part 1 answer: {part1(lines[0])} Part 2 answer: {part2(lines[0])}")

    except OSError:
        print("Error opening the file, try again")
        sys.exit(1)
