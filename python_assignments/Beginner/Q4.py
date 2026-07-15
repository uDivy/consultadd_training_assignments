def sum_of_odds(start, end):
    low = min(start, end)
    high = max(start, end)
    
    odd_sum = 0
    for num in range(low, high + 1):
        if num % 2 != 0:
            odd_sum += num
    return odd_sum

def main():
    try:
        start = int(input("Enter the start number: "))
        end = int(input("Enter the end number: "))
        result = sum_of_odds(start, end)
        print(f"The sum of all odd numbers between {start} and {end} (inclusive) is: {result}")
    except ValueError:
        print("Please enter valid integers.")

if __name__ == "__main__":
    main()
