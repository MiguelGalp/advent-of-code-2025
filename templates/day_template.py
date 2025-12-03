import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.input_helpers import read_input, parse_lines

def part1(data):
    lines = parse_lines(data)
    # TODO: Solve part 1
    return None

def part2(data):
    lines = parse_lines(data)
    # TODO: Solve part 2
    return None

if __name__ == "__main__":
    day = "01" # TODO: Update day
    print(f"--- Day {day} ---")
    
    try:
        data = read_input(day)
        print(f"Part 1: {part1(data)}")
        print(f"Part 2: {part2(data)}")
    except FileNotFoundError:
        print(f"Input file for Day {day} not found. Make sure day_{day}/input.txt exists.")
