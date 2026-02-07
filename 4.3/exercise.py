# Challenge 4.3: Match Hex Colors (Medium)

import re

# Hex color pattern
hex_color_pattern = r"#?[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?"

def match_hex_colors(text):
    """Extract valid hex colors from text."""
    return re.findall(hex_color_pattern, text)

def run_tests():
    print("\nChallenge 3: Hex Colors")
    text = "#FF00AA #F0A #GGGGGG"
    print(match_hex_colors(text))  # ['FF00AA', 'F0A']
    print()
    print("Additional test cases:")
    text2 = "Colors: #fff, #000, #123ABC #XYZZZ"
    print(match_hex_colors(text2))
    text3 = "CSS rule: background: #FFF; border: 1px solid #333;"
    print(match_hex_colors(text3))

if __name__ == "__main__":
    run_tests()
