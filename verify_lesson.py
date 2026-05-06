#!/usr/bin/env python3
"""Verification script for the Python Learning Program lesson scaffold."""
import sys
import importlib.util

# Test lesson module imports
sys.path.insert(0, 'lessons/01-basics/02-strings')
import lesson
print(f"lesson module: {dir(lesson)}")

# Verify lesson functions exist
assert hasattr(lesson, 'greet'), "lesson.greet missing"
assert hasattr(lesson, 'truncate'), "lesson.truncate missing"
assert hasattr(lesson, 'count_words'), "lesson.count_words missing"
print("✓ All lesson functions present")

# Verify solution can be loaded
spec = importlib.util.spec_from_file_location("solution", "solutions/01-basics/02-strings/lesson.py")
solution = importlib.util.module_from_spec(spec)
spec.loader.exec_module(solution)

assert hasattr(solution, 'greet'), "solution.greet missing"
assert hasattr(solution, 'truncate'), "solution.truncate missing"
assert hasattr(solution, 'count_words'), "solution.count_words missing"
print("✓ All solution functions present")

# Verify solution functions work correctly
assert solution.greet("Alice") == "Hello, Alice!", "greet failed"
assert solution.truncate("Hello World", 5) == "Hello...", "truncate failed"
assert solution.count_words("Hello World") == 2, "count_words failed"
print("✓ Solution functions work correctly")

print("\nAll verification checks passed!")