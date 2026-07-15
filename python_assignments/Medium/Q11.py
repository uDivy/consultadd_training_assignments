def split_strings_to_characters(string_list):
    return list(map(list, string_list))

if __name__ == "__main__":
    input_str = input("Enter strings (separated by spaces): ")
    color_list = input_str.split()
    print(split_strings_to_characters(color_list))