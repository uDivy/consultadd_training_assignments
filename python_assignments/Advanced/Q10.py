def count_walked_away(n, s):
    occupied = set()
    walked_away = set()
    visited = set()

    for char in s:
        if char not in visited:
            visited.add(char)
            if len(occupied) < n:
                occupied.add(char)
            else:
                walked_away.add(char)
        else:
            if char in occupied:
                occupied.remove(char)

    return len(walked_away)

if __name__ == "__main__":
    try:
        n = int(input("Enter the number of computers: "))
        s = input("Enter the sequence of customers: ").strip().upper()
        result = count_walked_away(n, s)
        print("Number of customers walked away:", result)
    except ValueError:
        print("Invalid input. Please enter an integer for the number of computers.")
