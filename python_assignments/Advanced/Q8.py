def parse_encoded_string(encoded_str):
    parts = [part for part in encoded_str.split("0") if part]
    if len(parts) >= 3:
        return {
            "first_name": parts[0],
            "last_name": parts[1],
            "id": parts[2]
        }
    return {"first_name": "", "last_name": "", "id": ""}

if __name__ == "__main__":
    user_input = input("Enter the encoded string: ").strip()
    
    result = parse_encoded_string(user_input)
    print("Parsed Dictionary:")
    print(result)
