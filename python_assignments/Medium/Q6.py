def is_power_of_two(n):
    if n <= 0:
        return False
    if n == 1:
        return True
    if n % 2 != 0:
        return False
    return is_power_of_two(n // 2)

if __name__ == "__main__":
    num = int(input("Enter an integer: "))
    print(f"Is {num} a power of two? {is_power_of_two(num)}")

