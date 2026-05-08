import unittest
import importlib


class TestPytestParametrizationLesson(unittest.TestCase):
    """Tests for the pytest parametrization lesson."""

    def setUp(self):
        """Reload the lesson module to get fresh imports."""
        import lesson
        importlib.reload(lesson)

    def test_is_palindrome_returns_true_for_simple_palindrome(self):
        """The is_palindrome function should return True for simple palindromes."""
        import lesson

        result = lesson.is_palindrome("racecar")
        self.assertTrue(result)

    def test_is_palindrome_returns_false_for_non_palindrome(self):
        """The is_palindrome function should return False for non-palindromes."""
        import lesson

        result = lesson.is_palindrome("hello")
        self.assertFalse(result)

    def test_is_palindrome_ignores_case(self):
        """The is_palindrome function should ignore case."""
        import lesson

        result = lesson.is_palindrome("Racecar")
        self.assertTrue(result)

    def test_is_palindrome_ignores_spaces(self):
        """The is_palindrome function should ignore spaces."""
        import lesson

        result = lesson.is_palindrome("A man a plan a canal")
        self.assertTrue(result)

    def test_fizzbuzz_returns_fizz_for_divisible_by_3(self):
        """The fizzbuzz function should return 'Fizz' for numbers divisible by 3."""
        import lesson

        result = lesson.fizzbuzz(3)
        self.assertEqual(result, "Fizz")

    def test_fizzbuzz_returns_buzz_for_divisible_by_5(self):
        """The fizzbuzz function should return 'Buzz' for numbers divisible by 5."""
        import lesson

        result = lesson.fizzbuzz(5)
        self.assertEqual(result, "Buzz")

    def test_fizzbuzz_returns_fizzbuzz_for_divisible_by_3_and_5(self):
        """The fizzbuzz function should return 'FizzBuzz' for numbers divisible by both 3 and 5."""
        import lesson

        result = lesson.fizzbuzz(15)
        self.assertEqual(result, "FizzBuzz")

    def test_fizzbuzz_returns_string_for_other_numbers(self):
        """The fizzbuzz function should return string representation for other numbers."""
        import lesson

        result = lesson.fizzbuzz(7)
        self.assertEqual(result, "7")

    def test_fizzbuzz_returns_string_for_1(self):
        """The fizzbuzz function should work for 1."""
        import lesson

        result = lesson.fizzbuzz(1)
        self.assertEqual(result, "1")


if __name__ == "__main__":
    unittest.main()