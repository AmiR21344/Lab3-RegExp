# Challenge 4.2: Extract Dates (Medium)

import re

# Pattern for DD/MM/YYYY or MM-DD-YYYY formats
date_pattern = r"\b(\d{1,2})[/-](\d{1,2})[/-](\d{4})\b"

def extract_dates(text):
    """Extract all dates from text in DD/MM/YYYY or MM-DD-YYYY formats."""
    matches = re.findall(date_pattern, text)
    return matches

def run_tests():
    print("\nChallenge 2: Dates")
    text = "Meeting on 12/25/2023 and 01-01-2024"
    print(extract_dates(text))  # [('12', '25', '2023'), ('01', '01', '2024')]
    print()
    print("Additional test cases:")
    text2 = "Important dates: 05/10/2025, 31-12-2026, 15/06/2023"
    print(extract_dates(text2))
    text3 = "No dates here in this sentence"
    print(extract_dates(text3))  # []

if __name__ == "__main__":
    run_tests()
