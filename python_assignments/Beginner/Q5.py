def calculate_factorial(n):
    if n < 0:
        return None
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i
    return factorial

def main():
    try:
        num = int(input("Enter a non-negative integer: "))
        result = calculate_factorial(num)
        if result is None:
            print("Factorial is not defined for negative numbers.")
        else:
            print(f"The factorial of {num} is {result}")
    except ValueError:
        print("Please enter a valid integer.")

if __name__ == "__main__":
    main()
