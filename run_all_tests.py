#!/usr/bin/env python3
"""
Run all Part 4 challenge tests
"""

import sys
import importlib.util

def run_test(challenge_num):
    """Run tests for a specific challenge."""
    filepath = f"4.{challenge_num}/exercise.py"
    spec = importlib.util.spec_from_file_location(f"challenge_{challenge_num}", filepath)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.run_tests()

if __name__ == "__main__":
    print("=" * 70)
    print("Running All Part 4 Challenge Tests")
    print("=" * 70)
    
    for challenge_num in range(1, 11):
        try:
            run_test(challenge_num)
        except Exception as e:
            print(f"\n✗ Challenge {challenge_num} failed: {e}")
    
    print("\n" + "=" * 70)
    print("All tests completed!")
    print("=" * 70)
