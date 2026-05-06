import unittest
import importlib


class TestStringsLesson(unittest.TestCase):
    """Tests for the strings lesson."""

    def setUp(self):
        """Reload the lesson module to get fresh imports."""
        import lesson
        importlib.reload(lesson)

    def test_greet_returns_greeting(self):
        """The greet function should return a proper greeting."""
        import lesson

        result = lesson.greet("Alice")
        self.assertEqual(result, "Hello, Alice!")

    def test_greet_with_different_name(self):
        """The greet function should work with different names."""
        import lesson

        result = lesson.greet("Bob")
        self.assertEqual(result, "Hello, Bob!")

    def test_truncate_shortens_long_text(self):
        """The truncate function should shorten long text."""
        import lesson

        result = lesson.truncate("Hello World", 5)
        self.assertEqual(result, "Hello...")

    def test_truncate_keeps_short_text(self):
        """The truncate function should keep short text unchanged."""
        import lesson

        result = lesson.truncate("Hi", 10)
        self.assertEqual(result, "Hi")

    def test_count_words_returns_correct_count(self):
        """The count_words function should count words correctly."""
        import lesson

        result = lesson.count_words("Hello World")
        self.assertEqual(result, 2)

    def test_count_words_with_multiple_spaces(self):
        """The count_words function should handle multiple spaces."""
        import lesson

        result = lesson.count_words("Hello  World")
        self.assertEqual(result, 2)

    def test_count_words_with_empty_string(self):
        """The count_words function should return 0 for empty string."""
        import lesson

        result = lesson.count_words("")
        self.assertEqual(result, 0)


if __name__ == "__main__":
    unittest.main()