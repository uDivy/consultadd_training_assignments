def check_divisibility(number):
    if number % 3 == 0 and number % 5 == 0:
        print("Consultadd - Python Training")
    elif number % 3 == 0:
        print("Consultadd")
    elif number % 5 == 0:
        print("Python Training")
    else:
        print(f"Number {number} is not divisible by 3 or 5.")

if __name__ == "__main__":
    try:
        user_input = input("Enter a number: ")
        num = int(user_input)
        check_divisibility(num)
    except ValueError:
        print("Please enter a valid integer.")
