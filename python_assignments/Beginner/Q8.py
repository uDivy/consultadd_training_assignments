import math

def calculate_lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // math.gcd(a, b)

def main():
    try:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        lcm = calculate_lcm(num1, num2)
        print(f"LCM of {num1} and {num2} are: {lcm}")
    except ValueError:
        print("Please enter valid integers.")

if __name__ == "__main__":
    main()
