def sum_digits(num_str):
    return sum(int(digit) for digit in num_str if digit.isdigit())

def main():
    user_input = input("Enter a number: ")
    first_sum = sum_digits(user_input)
    print(f"Sum_of_digits = {first_sum}")
    
    current_sum = first_sum
    while current_sum >= 10:
        current_sum = sum_digits(str(current_sum))
        
    print(f"Final Output: {current_sum}")

if __name__ == "__main__":
    main()
