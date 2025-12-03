import os
import sys
import shutil

def setup_day(day):
    day_str = str(day).zfill(2)
    folder_name = f"day_{day_str}"
    
    if os.path.exists(folder_name):
        print(f"Folder {folder_name} already exists.")
        return

    os.makedirs(folder_name)
    print(f"Created folder: {folder_name}")

    # Create empty input files
    open(os.path.join(folder_name, 'input.txt'), 'w').close()
    open(os.path.join(folder_name, 'example.txt'), 'w').close()
    print(f"Created input.txt and example.txt in {folder_name}")

    # Copy template
    template_path = os.path.join('templates', 'day_template.py')
    solution_path = os.path.join(folder_name, 'solution.py')
    
    if os.path.exists(template_path):
        shutil.copy(template_path, solution_path)
        
        # Update the day variable in the solution file
        with open(solution_path, 'r') as f:
            content = f.read()
        
        content = content.replace('day = "01"', f'day = "{day_str}"')
        
        with open(solution_path, 'w') as f:
            f.write(content)
            
        print(f"Created solution.py in {folder_name} from template")
    else:
        print("Template file not found at templates/day_template.py")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python setup_day.py <day_number>")
        sys.exit(1)
    
    setup_day(sys.argv[1])
