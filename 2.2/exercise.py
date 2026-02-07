# Exercise 2.2: Metacharacters

import re

print("=" * 60)
print("2.2 Metacharacters")
print("=" * 60)

# 1. . (Any character except newline)
print("\n1. . (Any character except newline):")
pattern1 = r"c.t"  # Matches 'c' + any char + 't'
text1 = "cat, cot, cut"
matches1 = re.findall(pattern1, text1)
print(f"Pattern: r'{pattern1}'")
print(f"Text: '{text1}'")
print(f"Matches: {matches1}\n")

# 2. ^ (Start of string)
print("2. ^ (Start of string):")
pattern2 = r"^Hello"
text2 = "Hello World"
text2b = "Say Hello"
print(f"Pattern: r'{pattern2}'")
print(f"'{text2}' -> {bool(re.match(pattern2, text2))}")
print(f"'{text2b}' -> {bool(re.search(pattern2, text2b))}\n")

# 3. $ (End of string)
print("3. $ (End of string):")
pattern3 = r"\.com$"
text3a = "example.com"
text3b = "example.com.uk"
print(f"Pattern: r'{pattern3}'")
print(f"'{text3a}' -> {bool(re.search(pattern3, text3a))}")
print(f"'{text3b}' -> {bool(re.search(pattern3, text3b))}\n")

# 4. * (0 or more repetitions)
print("4. * (0 or more repetitions):")
pattern4 = r"ab*c"  # 'a' + 0 or more 'b' + 'c'
texts4 = ["ac", "abc", "abbc", "abbbc"]
print(f"Pattern: r'{pattern4}'")
for text in texts4:
    print(f"'{text}' -> {bool(re.search(pattern4, text))}")
print()

# 5. + (1 or more repetitions)
print("5. + (1 or more repetitions):")
pattern5 = r"ab+c"  # 'a' + 1 or more 'b' + 'c'
texts5 = ["ac", "abc", "abbc", "abbbc"]
print(f"Pattern: r'{pattern5}'")
for text in texts5:
    print(f"'{text}' -> {bool(re.search(pattern5, text))}")
print()

# 6. ? (0 or 1 repetition)
print("6. ? (0 or 1 repetition):")
pattern6 = r"colou?r"  # 'color' or 'colour'
texts6 = ["color", "colour", "coloor"]
print(f"Pattern: r'{pattern6}'")
for text in texts6:
    print(f"'{text}' -> {bool(re.search(pattern6, text))}")
print()

# 7. {n} (Exactly n repetitions)
print("7. {n} (Exactly n repetitions):")
pattern7 = r"a{3}"  # Exactly 3 'a's
texts7 = ["aa", "aaa", "aaaa"]
print(f"Pattern: r'{pattern7}'")
for text in texts7:
    print(f"'{text}' -> {bool(re.search(pattern7, text))}")
print()

# 8. [] (Character class)
print("8. [] (Character class):")
pattern8 = r"[aeiou]"  # Any vowel
text8 = "hello"
matches8 = re.findall(pattern8, text8)
print(f"Pattern: r'{pattern8}'")
print(f"Text: '{text8}'")
print(f"Matches: {matches8}\n")

# Character class with range
pattern8b = r"[a-z]"  # Any lowercase letter
text8b = "Hello123"
matches8b = re.findall(pattern8b, text8b)
print(f"Pattern: r'{pattern8b}' (lowercase letters)")
print(f"Text: '{text8b}'")
print(f"Matches: {matches8b}\n")

# 9. \d, \s, \w (Shortcuts)
print("9. \\ (Escape special chars or shortcuts):")
print("   \\d - digit, \\s - space, \\w - word character")
pattern9a = r"\d"  # Any digit
pattern9b = r"\s"  # Any whitespace
pattern9c = r"\w"  # Any word character
text9 = "Hello 123 World"
print(f"Text: '{text9}'")
print(f"Digits (\\d): {re.findall(pattern9a, text9)}")
print(f"Spaces (\\s): {re.findall(pattern9b, text9)}")
print(f"Word chars (\\w): {re.findall(pattern9c, text9)}\n")

# 10. | (OR operator)
print("10. | (OR operator):")
pattern10 = r"cat|dog"  # 'cat' or 'dog'
texts10 = ["I have a cat", "I have a dog", "I have a bird"]
print(f"Pattern: r'{pattern10}'")
for text in texts10:
    match = re.search(pattern10, text)
    print(f"'{text}' -> {bool(match)}")
print()

# 11. () (Grouping)
print("11. () (Grouping):")
pattern11 = r"(ab)+"  # 1 or more 'ab'
texts11 = ["ab", "abab", "ababab", "aabb"]
print(f"Pattern: r'{pattern11}'")
for text in texts11:
    print(f"'{text}' -> {bool(re.search(pattern11, text))}")
print()

# SSN Example from instructions
print("=" * 60)
print("SSN Format Example")
print("=" * 60)
pattern_ssn = r"\d{3}-\d{2}-\d{4}"  # SSN format like 123-45-6789
text_ssn = "My SSN is 123-45-6789"
match_ssn = re.search(pattern_ssn, text_ssn)
if match_ssn:
    print(f"Valid SSN found: {match_ssn.group()}")
else:
    print("Invalid SSN")
print()

# Exercise: Match emails
print("=" * 60)
print("EXERCISE: Match emails like 'user@example.com'")
print("=" * 60)
pattern_email = r"\w+@\w+\.\w+"
emails = [
    "user@example.com",
    "john.doe@company.org",
    "alice123@domain.co.uk",
    "invalid@.com",
    "@example.com",
    "user@example"
]

print(f"Pattern: r'{pattern_email}'\n")
for email in emails:
    match = re.match(pattern_email, email)
    status = "✓ Match" if match else "✗ No match"
    print(f"{status:12} : {email}")
