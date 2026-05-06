import unittest
import importlib


class TestParametersLesson(unittest.TestCase):
    """Tests for the parameters lesson."""

    def setUp(self):
        """Reload the lesson module to get fresh imports."""
        import lesson
        importlib.reload(lesson)

    def test_add_returns_sum(self):
        """The add function should return the sum of two numbers."""
        import lesson

        result = lesson.add(2, 3)
        self.assertEqual(result, 5)

    def test_add_with_negative_numbers(self):
        """The add function should work with negative numbers."""
        import lesson

        result = lesson.add(-1, 1)
        self.assertEqual(result, 0)

    def test_multiply_returns_product(self):
        """The multiply function should return the product of two numbers."""
        import lesson

        result = lesson.multiply(3, 4)
        self.assertEqual(result, 12)

    def test_multiply_with_zero(self):
        """The multiply function should return 0 when multiplying by zero."""
        import lesson

        result = lesson.multiply(5, 0)
        self.assertEqual(result, 0)

    def test_describe_person_returns_description(self):
        """The describe_person function should return a proper description."""
        import lesson

        result = lesson.describe_person("Alice", 30)
        self.assertEqual(result, "Alice is 30 years old.")

    def test_describe_person_with_different_values(self):
        """The describe_person function should work with different values."""
        import lesson

        result = lesson.describe_person("Bob", 25)
        self.assertEqual(result, "Bob is 25 years old.")


if __name__ == "__main__":
    unittest.main()