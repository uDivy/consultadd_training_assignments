def count_letters_and_digits(text):
    letters = 0
    digits = 0
    for char in text:
        if char.isalpha():
            letters += 1
        elif char.isdigit():
            digits += 1
    return letters, digits

if __name__ == "__main__":
    user_input = input("Enter a string: ")
    alphabets, numbers = count_letters_and_digits(user_input)
    print(f"Alphabets: {alphabets} & Number : {numbers}")
