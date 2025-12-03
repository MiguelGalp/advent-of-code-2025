import os

def read_input(day, file_name='input.txt'):
    """
    Reads the input file for a specific day.
    Assumes the file is located at day_XX/input.txt relative to the project root.
    """
    # Pad day with zero if needed
    day_str = str(day).zfill(2)
    file_path = os.path.join(f'day_{day_str}', file_name)
    
    with open(file_path, 'r') as f:
        return f.read().strip()

def parse_lines(data):
    """
    Splits the input data into a list of lines.
    """
    return data.split('\n')

def parse_grid(data):
    """
    Parses the input data into a 2D grid (list of lists of characters).
    """
    return [list(line) for line in data.split('\n')]
