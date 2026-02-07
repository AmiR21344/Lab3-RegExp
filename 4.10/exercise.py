# Challenge 4.10: Emulate a Simple Calculator Parser (Hard)

import re

def tokenize_calc(expression):
    """Tokenize a mathematical expression using regex."""
    # Pattern matches: numbers (including decimals), operators, parentheses
    pattern = r"(\d+\.?\d*|[+\-*/%]|[()])"
    tokens = re.findall(pattern, expression.replace(" ", ""))
    return tokens

def run_tests():
    print("\nChallenge 10: Calculator Tokens")
    expr = "2 + 3 * (4 - 1)"
    print(tokenize_calc(expr))  # ['2', '+', '3', '*', '(', '4', '-', '1', ')']
    print()
    print("Additional test cases:")
    expr2 = "100/5-3*2"
    print(tokenize_calc(expr2))
    expr3 = "(10+20)*(5-2)"
    print(tokenize_calc(expr3))
    expr4 = "3.5 + 2.5 * 4"
    print(tokenize_calc(expr4))

if __name__ == "__main__":
    run_tests()
