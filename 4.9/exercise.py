# Challenge 4.9: Match Balanced Brackets (Hard)

import re

def is_balanced_brackets(text):
    """Check if brackets are balanced using simple counting."""
    stack = []
    pairs = {'(': ')', '[': ']', '{': '}'}
    
    for char in text:
        if char in pairs:
            stack.append(char)
        elif char in pairs.values():
            if not stack or pairs[stack.pop()] != char:
                return False
    
    return len(stack) == 0

def run_tests():
    print("\nChallenge 9: Balanced Brackets")
    print(is_balanced_brackets("([]{})"))  # True
    print(is_balanced_brackets("([)]"))    # False    print()
    print("Additional test cases:")
    print(is_balanced_brackets("()"))      # True
    print(is_balanced_brackets("({[]})"))  # True
    print(is_balanced_brackets("((()))"))  # True
    print(is_balanced_brackets("([)]}"))   # False
    print(is_balanced_brackets("["))       # False
if __name__ == "__main__":
    run_tests()
