# Challenge 4.1: Validate IPv4 Address (Medium)

import re

# IPv4 regex pattern
# Each octet can be: 0-255
# 25[0-5]: 250-255
# 2[0-4]\d: 200-249
# 1\d\d: 100-199
# [1-9]?\d: 0-99

ipv4_pattern = r"^(?:(?:25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)\.){3}(?:25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)$"

def is_valid_ipv4(ip):
    """Validate an IPv4 address."""
    return bool(re.match(ipv4_pattern, ip))

def run_tests():
    print("Challenge 1: IPv4")
    print(is_valid_ipv4("192.168.1.1"))  # True
    print(is_valid_ipv4("256.0.0.1"))    # False
    print(is_valid_ipv4("192.168.1"))    # False
    print()
    print("Additional test cases:")
    print(is_valid_ipv4("255.255.255.255"))  # True
    print(is_valid_ipv4("10.0.0.1"))         # True
    print(is_valid_ipv4("0.0.0.0"))          # True
    print(is_valid_ipv4("192.168.1.300"))    # False

if __name__ == "__main__":
    run_tests()
