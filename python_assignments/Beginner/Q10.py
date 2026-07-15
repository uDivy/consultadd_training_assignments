def reverse_words(sentence):
    words = sentence.split()
    reversed_words = words[::-1]
    return " ".join(reversed_words)

def main():
    user_input = input("Enter a sentence: ")
    result = reverse_words(user_input)
    print(f'Output after reverse = "{result}"')

if __name__ == "__main__":
    main()
