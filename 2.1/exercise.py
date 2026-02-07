# Exercise 2.1: Importing and Basic Matching

import re

print("=" * 50)
print("2.1 Importing and Basic Matching")
print("=" * 50)

# re.search(): Finds first match anywhere
print("\n1. re.search() - Find first match anywhere:")
text = "The rain in Spain"
match = re.search("rain", text)
if match:
    print("Found:", match.group())  # Outputs: Found: rain


# re.match(): Checks if pattern matches at string start
print("\n2. re.match() - Check if pattern matches at string start:")
match1 = re.match("The", text)
if match1:
    print("Match found at start:", match1.group())  # Outputs: Match found at start: The

match2 = re.match("rain", text)
if match2:
    print("Match found:", match2.group())
else:
    print("No match at start for 'rain'")  # This will execute


# re.findall(): Returns all matches as a list
print("\n3. re.findall() - Find all matches:")
text2 = "apple apple orange apple banana"
fruits = re.findall("apple", text2)
print("All matches for 'apple':", fruits)  # Outputs: ['apple', 'apple', 'apple']


# Simple patterns: Literal characters match themselves
print("\n4. Simple patterns with literal characters:")
text3 = "The cat sat on the mat."
match3 = re.search("cat", text3)
if match3:
    print("Found 'cat' at position:", match3.start(), "- Text:", match3.group())


# Exercise: Search for "cat" in "The cat sat on the mat." using re.search()
print("\n" + "=" * 50)
print("EXERCISE: Search for 'cat' in 'The cat sat on the mat.'")
print("=" * 50)

text_exercise = "The cat sat on the mat."
search_word = "cat"

result = re.search(search_word, text_exercise)
if result:
    print(f"✓ Found '{search_word}' in '{text_exercise}'")
    print(f"  Position: {result.start()}")
    print(f"  Match: {result.group()}")
else:
    print(f"✗ '{search_word}' not found in '{text_exercise}'")

# Additional example: Find all occurrences of "at"
print("\n" + "=" * 50)
print("Bonus: Find all occurrences of 'at' in the sentence")
print("=" * 50)
all_matches = re.findall("at", text_exercise)
print(f"All matches for 'at': {all_matches}")
print(f"Total occurrences: {len(all_matches)}")
