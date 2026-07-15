starts_with = lambda s, c: s.startswith(c)

if __name__ == "__main__":
    input_string = input("Enter the string: ")
    given_char = input("Enter the character to check: ")
    
    print(starts_with(input_string, given_char))
