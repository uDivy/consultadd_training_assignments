def are_anagrams(str1, str2):
    s1 = str1.replace(" ", "").lower()
    s2 = str2.replace(" ", "").lower()
    
    # An anagram must have the exact same characters when sorted
    return sorted(s1) == sorted(s2)

def main():
    str1 = input("Enter first string: ")
    str2 = input("Enter second string: ")
    
    result = are_anagrams(str1, str2)
    print(result)

if __name__ == "__main__":
    main()
