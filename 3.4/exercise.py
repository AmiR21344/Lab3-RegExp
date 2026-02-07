# Exercise 3.4: Compilation

import re
import time

print("=" * 60)
print("3.4 Compilation")
print("=" * 60)

# Pattern compilation for efficiency
print("\n1. Compiling Regex Patterns:")
print("-" * 60)

# Without compilation (less efficient for multiple uses)
pattern_string = r"\d+"
text = "I have 123 apples and 456 oranges"

print("Without compilation:")
print(f"Pattern: r'{pattern_string}'")
match1 = re.search(pattern_string, text)
match2 = re.findall(pattern_string, text)
print(f"search(): {match1.group() if match1 else 'No match'}")
print(f"findall(): {match2}\n")

# With compilation (more efficient for multiple uses)
print("With compilation:")
regex = re.compile(pattern_string)
print(f"Compiled pattern: {regex}")
match3 = regex.search(text)
match4 = regex.findall(text)
print(f"search(): {match3.group() if match3 else 'No match'}")
print(f"findall(): {match4}\n")

# Performance comparison
print("2. Performance Comparison:")
print("-" * 60)
test_text = "test123" * 1000
pattern = r"\d+"

# Without compilation
start = time.time()
for _ in range(10000):
    re.search(pattern, test_text)
time_without = time.time() - start

# With compilation
compiled = re.compile(pattern)
start = time.time()
for _ in range(10000):
    compiled.search(test_text)
time_with = time.time() - start

print(f"Time without compilation: {time_without:.4f}s")
print(f"Time with compilation: {time_with:.4f}s")
print(f"Speedup: {time_without / time_with:.2f}x faster\n")

# Using compiled regex with different methods
print("3. Using Compiled Regex Methods:")
print("-" * 60)

phone_pattern = re.compile(r"\d{3}-\d{3}-\d{4}")
text_phones = "Contact: 123-456-7890 or 555-123-4567"

print(f"Pattern: Phone numbers (XXX-XXX-XXXX)")
print(f"Text: '{text_phones}'")
print(f"search(): {phone_pattern.search(text_phones).group()}")
print(f"findall(): {phone_pattern.findall(text_phones)}\n")

# Exercise: re.sub() - Replace all digits with "#"
print("=" * 60)
print("EXERCISE: Use re.sub() to replace all digits")
print("=" * 60)

text_exercise = "My phone is 123-456-7890 and my ID is 987654"

# Method 1: Replace with "#" using re.sub()
pattern_digits = r"\d"
result1 = re.sub(pattern_digits, "#", text_exercise)
print(f"\nOriginal: '{text_exercise}'")
print(f"Replace digits with '#': '{result1}'")

# Method 2: Using compiled regex
compiled_digits = re.compile(r"\d")
result2 = compiled_digits.sub("#", text_exercise)
print(f"Replace digits with '#' (compiled): '{result2}'")

# Method 3: Replace consecutive digits with single "#"
pattern_consecutive = r"\d+"
result3 = re.sub(pattern_consecutive, "#", text_exercise)
print(f"Replace consecutive digits with '#': '{result3}'")

# Method 4: Replace with "X"
result4 = re.sub(r"\d", "X", text_exercise)
print(f"Replace digits with 'X': '{result4}'")

# Method 5: Replace with empty string (remove digits)
result5 = re.sub(r"\d", "", text_exercise)
print(f"Remove all digits: '{result5}'")

# Additional examples
print("\n" + "=" * 60)
print("Additional re.sub() Examples:")
print("=" * 60)

# Example 1: Mask email
email = "john.doe@example.com"
masked_email = re.sub(r"(\w+)@", "****@", email)
print(f"\nEmail masking:")
print(f"Original: {email}")
print(f"Masked: {masked_email}")

# Example 2: Format date
date_str = "2026-02-07"
formatted_date = re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", date_str)
print(f"\nDate reformatting:")
print(f"Original: {date_str} (YYYY-MM-DD)")
print(f"Formatted: {formatted_date} (DD/MM/YYYY)")

# Example 3: Remove extra spaces
text_spaces = "Hello    world   this  is   a   test"
cleaned = re.sub(r"\s+", " ", text_spaces)
print(f"\nRemove extra spaces:")
print(f"Original: '{text_spaces}'")
print(f"Cleaned: '{cleaned}'")
