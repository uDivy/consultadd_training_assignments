def find_common_elements(l1, l2):
    return [item for item in l1 if item in l2]

if __name__ == "__main__":
    input1 = input("Enter elements of the first list (separated by spaces): ")
    input2 = input("Enter elements of the second list (separated by spaces): ")
    
    # Split elements by space
    l1 = input1.split()
    l2 = input2.split()
    
    print("Common elements:", find_common_elements(l1, l2))
