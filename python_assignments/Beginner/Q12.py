def reverse_number(n):
    sign = -1 if n < 0 else 1
    n = abs(n)
    
    rev_num = 0
    while n > 0:
        remainder = n % 10
        rev_num = (rev_num * 10) + remainder
        n = n // 10
        
    return sign * rev_num

def main():
    try:
        num = int(input("Enter a number: "))
        revnum = reverse_number(num)
        print(f"revnum = {revnum}")
    except ValueError:
        print("Please enter a valid integer.")

if __name__ == "__main__":
    main()
