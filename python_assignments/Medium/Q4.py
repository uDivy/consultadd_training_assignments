def rotate_array(arr, d):
    if not arr:
        return arr
    n = len(arr)
    # Using circular indexing with % to get elements for the rotated array
    return [arr[(i - d) % n] for i in range(n)]

if __name__ == "__main__":
    input_str = input("Enter elements of the array (separated by spaces): ").split()
    D = int(input("Enter the number of steps to rotate (D): "))
    
    print("Original Array:", input_str)
    rotated = rotate_array(input_str, D)
    print(f"Array after rotation = {rotated}")