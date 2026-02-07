# Challenge 4.8: Extract Nested Parentheses (Hard)

import re

def extract_innermost(text):
    """Extract the innermost parenthesized content."""
    pattern = r"\(([^()]*)\)"
    while '(' in text:
        match = re.search(pattern, text)
        if match:
            text = match.group(1)
        else:
            break
    return text

def run_tests():
    print("\nChallenge 8: Nested Parentheses")
    text = "outer(inner(more))"
    print(extract_innermost(text))  # more
    print()
    print("Additional test cases:")
    text2 = "func(a(b(c(d))))"
    print(extract_innermost(text2))  # d
    text3 = "simple(content)"
    print(extract_innermost(text3))  # content
    text4 = "one(two(three(four(five))))"
    print(extract_innermost(text4))  # five

if __name__ == "__main__":
    run_tests()
