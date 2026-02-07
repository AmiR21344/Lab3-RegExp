# Challenge 4.6: Validate Password (Hard)

import re

def is_valid_password(password):
    """
    Validate password using regex lookaheads.
    Requirements:
    - At least 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character
    - No spaces
    """
    pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[!@#$%^&*()_+\-=\[\]{};:'\",./<>?])(?!.*\s).{8,}$"
    return bool(re.match(pattern, password))

def run_tests():
    print("\nChallenge 6: Password")
    print(is_valid_password("Passw0rd!"))  # True
    print(is_valid_password("password"))    # False
    print()
    print("Additional test cases:")
    print(is_valid_password("MyP@ssw0rd"))        # True
    print(is_valid_password("Short1!"))          # False (too short)
    print(is_valid_password("NoSpecial123"))     # False (no special char)
    print(is_valid_password("Pass123@Has Space")) # False (has space)

if __name__ == "__main__":
    run_tests()
