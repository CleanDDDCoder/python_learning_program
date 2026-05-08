import unittest
import importlib


class TestPytestAssertionsLesson(unittest.TestCase):
    """Tests for the pytest assertions lesson."""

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
        """The multiply function should return 0 when multiplying by 0."""
        import lesson

        result = lesson.multiply(5, 0)
        self.assertEqual(result, 0)

    def test_is_even_returns_true_for_even(self):
        """The is_even function should return True for even numbers."""
        import lesson

        result = lesson.is_even(4)
        self.assertTrue(result)

    def test_is_even_returns_false_for_odd(self):
        """The is_even function should return False for odd numbers."""
        import lesson

        result = lesson.is_even(3)
        self.assertFalse(result)

    def test_is_even_returns_true_for_zero(self):
        """The is_even function should return True for zero."""
        import lesson

        result = lesson.is_even(0)
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()