def access_list_element(lst, index):
    try:
        element = lst[index]
        print(f"Successfully accessed index {index}: {element}")
    except IndexError as e:
        print(f"IndexError caught! Index {index} is out of range. Details: {e}")

if __name__ == "__main__":
    input_str = input("Enter elements of the list (separated by spaces): ")
    my_list = input_str.split()
    try:
        index = int(input("Enter the index to access: "))
        access_list_element(my_list, index)
    except ValueError:
        print("Please enter a valid integer for the index.")

