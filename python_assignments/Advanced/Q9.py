def run_length_encode(input_str):
    if not input_str:
        return ""

    encoded = []
    current_char = input_str[0]
    count = 1

    for char in input_str[1:]:
        if char == current_char:
            count += 1
        else:
            encoded.append(f"{current_char}{count}")
            current_char = char
            count = 1
    encoded.append(f"{current_char}{count}")

    return "".join(encoded)

if __name__ == "__main__":
    user_input = input("Enter the string to encode: ")
    result = run_length_encode(user_input)
    print("Run-length encoded string:", result)
