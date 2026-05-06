import unittest
import importlib


class TestFunctionsLesson(unittest.TestCase):
    """Tests for the functions lesson."""

    def setUp(self):
        """Reload the lesson module to get fresh imports."""
        import lesson
        importlib.reload(lesson)

    def test_hello_returns_hello_world(self):
        """The hello function should return 'Hello, World!'"""
        import lesson

        result = lesson.hello()
        self.assertEqual(result, "Hello, World!")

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


if __name__ == "__main__":
    unittest.main()