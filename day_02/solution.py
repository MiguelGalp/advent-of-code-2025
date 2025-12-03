import sys
import os
import array
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.input_helpers import read_input, parse_lines

def part1(data):
    lines = parse_lines(data)
    invalid_ids = []
    
    for line in lines:
        if not line: continue
        
        # Split by commas to get individual ranges
        ranges = line.split(",")
        
        for range_str in ranges:
            parts = range_str.split("-")
            start = int(parts[0])
            end = int(parts[1])
            
            for number in range(start, end + 1):
                s = str(number)
                length = len(s)
                
                if length % 2 != 0:
                    continue  # Skip odd-length numbers
                
                half = length // 2
                first_half = s[:half]
                second_half = s[half:]
                
                if first_half == second_half:
                    invalid_ids.append(number)
    
    return sum(invalid_ids)
    
def part2(data):
    # TODO: Solve part 2
    return None

if __name__ == "__main__":
    day = "02" # TODO: Update day
    print(f"--- Day {day} ---")
    
    try:
        data = read_input(day)
        print(f"Part 1: {part1(data)}")
        print(f"Part 2: {part2(data)}")
    except FileNotFoundError:
        print(f"Input file for Day {day} not found. Make sure day_{day}/input.txt exists.")
