def JtoI(file_path):
    with open(file_path, 'r') as file:
        content = file.read()
        # Replace 'J' with 'I' and 'j' with 'i'
        corrected = content.replace('J', 'I').replace('j', 'i')
        print(corrected)

if __name__ == "__main__":
    file_name = input("Enter the file path (default: words.txt): ").strip()
    if not file_name:
        file_name = "words.txt"

    try:
        JtoI(file_name)
    except FileNotFoundError:
        print(f"Error: The file '{file_name}' was not found.")
