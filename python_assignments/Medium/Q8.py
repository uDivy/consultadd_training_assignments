def count_vowels(s):
    """
    Counts the number of vowels in a given string.
    """
    vowels = set("aeiouAEIOU")
    return sum(1 for char in s if char in vowels)

if __name__ == "__main__":
    string = input("Enter a string: ")
    print(f"Number of vowels: {count_vowels(string)}")
