# Challenge 4.7: Find Duplicated Words (Medium)

import re

def find_duplicated_words(text):
    """Find duplicated words in text (case-insensitive)."""
    pattern = r"\b(\w+)\s+\1\b"
    matches = re.finditer(pattern, text, re.IGNORECASE)
    return list(set([m.group(1) for m in matches]))

def run_tests():
    print("\nChallenge 7: Duplicated Words")
    text = "This is is a test test case"
    print(find_duplicated_words(text))  # ['is', 'test']
    print()
    print("Additional test cases:")
    text2 = "The the quick brown fox fox"
    print(find_duplicated_words(text2))
    text3 = "No duplicates here in this sentence"
    print(find_duplicated_words(text3))  # []
    text4 = "and and again AGAIN and and stuff"
    print(find_duplicated_words(text4))

if __name__ == "__main__":
    run_tests()
