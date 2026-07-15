def find_pair_count(arr, k):
    count = 0
    seen = {}
    for num in arr:
        target = k - num
        if target in seen:
            count += seen[target]
        seen[num] = seen.get(num, 0) + 1
    return count

if __name__ == "__main__":
    try:
        arr_input = input("Enter integers for the array (separated by spaces): ")
        arr = [int(x) for x in arr_input.split()]
        k = int(input("Enter the target sum (K): "))
        print(f"Pair count: {find_pair_count(arr, k)}")
    except ValueError:
        print("Invalid input. Please ensure you enter integers.")
