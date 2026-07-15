def filter_even_length_words(file_path):
    result = []
    with open(file_path, 'r') as file:
        for line in file:
            words = line.split()
            even_words = [word for word in words if len(word) % 2 == 0]
            result.append(" ".join(even_words))
    return result

if __name__ == "__main__":
    file_name = input("Enter the file path (default: doc.txt): ").strip()
    if not file_name:
        file_name = "doc.txt"

    try:
        even_lines = filter_even_length_words(file_name)
        print("\nEven length strings/words line-by-line:")
        for line in even_lines:
            print(line)
    except FileNotFoundError:
        print(f"Error: The file '{file_name}' was not found.")
