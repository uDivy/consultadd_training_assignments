def count_lines_in_file(file_path):
    line_count = 0
    with open(file_path, 'r') as file:
        for _ in file:
            line_count += 1
    return line_count

if __name__ == "__main__":
    file_name = input("Enter the file path (default: demo.txt): ").strip()
    if not file_name:
        file_name = "demo.txt"

    try:
        total_lines = count_lines_in_file(file_name)
        print(f"Total number of lines in '{file_name}': {total_lines}")
    except FileNotFoundError:
        print(f"Error: The file '{file_name}' was not found.")
