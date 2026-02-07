# Challenge 4.4: Parse URLs (Hard)

import re

# URL parsing with named groups
url_pattern = r"^(?P<protocol>\w+)://(?P<domain>[a-zA-Z0-9.-]+)(?P<path>\/[^?]*)?(?:\?(?P<query>.*))?$"

def parse_url(url):
    """Parse a URL into protocol, domain, path, and query."""
    match = re.match(url_pattern, url)
    if match:
        result = match.groupdict()
        if result['protocol']:
            result['protocol'] = result['protocol'] + '://'
        return result
    return None

def run_tests():
    print("\nChallenge 4: URL Parsing")
    url = "https://example.com/path?query=val"
    print(parse_url(url))  # {'protocol': 'https://', 'domain': 'example.com', 'path': '/path', 'query': 'query=val'}
    print()
    print("Additional test cases:")
    url2 = "http://github.com/user/repo"
    print(parse_url(url2))
    url3 = "ftp://files.example.com/download"
    print(parse_url(url3))

if __name__ == "__main__":
    run_tests()
