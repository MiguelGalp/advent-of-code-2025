import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.input_helpers import read_input, parse_lines

def part1(data):
    lines = parse_lines(data)
    dial = 50
    password = 0

    for line in lines:
        if not line: continue
        if line[0] == "L":
            dial = (dial - int(line[1:])) % 100
        else:
            dial = (dial + int(line[1:])) % 100
        if dial == 0:
            password += 1
    return password

def part2(data):
    lines = parse_lines(data)
    dial = 50
    rotateThruZero = 0
    for line in lines:
        if not line: continue
        
        direction = line[0]
        distance = int(line[1:])

        for _ in range(distance):
            if direction == "L":
                dial = (dial - 1) % 100
            else:
                dial = (dial + 1) % 100
            if dial == 0:
                rotateThruZero += 1
                
    return rotateThruZero

if __name__ == "__main__":
    day = "01" # TODO: Update day
    print(f"--- Day {day} ---")
    
    try:
        data = read_input(day)
        print(f"Part 1: {part1(data)}")
        print(f"Part 2: {part2(data)}")
    except FileNotFoundError:
        print(f"Input file for Day {day} not found. Make sure day_{day}/input.txt exists.")
