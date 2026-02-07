# Challenge 4.5: Remove HTML Tags (Medium)

import re

# Pattern to match HTML tags (including attributes)
html_tag_pattern = r"<[^>]+>"

def remove_html_tags(html_text):
    """Remove all HTML tags from text, leaving only content."""
    text = re.sub(html_tag_pattern, "", html_text)
    # Clean up whitespace
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def run_tests():
    print("\nChallenge 5: HTML Tags")
    text = "<p>Hello <b>World</b></p>"
    print(remove_html_tags(text))  # Hello World
    print()
    print("Additional test cases:")
    text2 = "<div class='container'><h1>Title</h1><p>Content here</p></div>"
    print(remove_html_tags(text2))
    text3 = '<a href="https://example.com">Click <strong>here</strong></a>'
    print(remove_html_tags(text3))

if __name__ == "__main__":
    run_tests()
