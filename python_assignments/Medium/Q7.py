def find_median(numbers):
    if not numbers:
        return None
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 1:
        return float(sorted_nums[mid])
    else:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2.0

if __name__ == "__main__":
    input_str = input("Enter numbers (separated by spaces): ")
    number_list = [float(x) for x in input_str.split()]
    print(f"Median: {find_median(number_list)}")

