def get_unique_elements(lst):
    return list(dict.fromkeys(lst))

if __name__ == "__main__":
    input_str = input("Enter elements of the list (separated by spaces): ")
    lst = [int(x) if x.isdigit() or (x.startswith('-') and x[1:].isdigit()) else x for x in input_str.split()]
    print("Original List:", lst)
    print("Unique Elements:", get_unique_elements(lst))