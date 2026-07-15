def find_stone_piles(n):
    if n <= 0:
        return []
    return [n + 2 * i for i in range(n)]

if __name__ == "__main__":
    n = int(input("Enter the number of piles (n): "))
    print(f"Stones in each pile = {find_stone_piles(n)}")


