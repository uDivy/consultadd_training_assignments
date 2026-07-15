def register_user():
    username = input("Enter username: ")
    max_attempts = 3
    for attempt in range(1, max_attempts + 1):
        password = input("Enter password: ")
        re_type_password = input("Re-Type Password: ")
        
        if password == re_type_password:
            print("Registration successful!")
            return True
        else:
            remaining = max_attempts - attempt
            if remaining > 0:
                print(f"Passwords do not match. You have {remaining} attempt(s) remaining.\n")
            else:
                print("Registration failed. Too many incorrect attempts.")
                return False

if __name__ == "__main__":
    register_user()
