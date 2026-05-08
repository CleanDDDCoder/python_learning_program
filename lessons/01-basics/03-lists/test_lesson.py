import unittest
import importlib


class TestListsLesson(unittest.TestCase):
    """Tests for the lists lesson."""

    def setUp(self):
        """Reload the lesson module to get fresh imports."""
        import lesson
        importlib.reload(lesson)

    def test_first_element_returns_first(self):
        """The first_element function should return the first element."""
        import lesson

        result = lesson.first_element([1, 2, 3])
        self.assertEqual(result, 1)

    def test_first_element_with_strings(self):
        """The first_element function should work with string lists."""
        import lesson

        result = lesson.first_element(["apple", "banana", "cherry"])
        self.assertEqual(result, "apple")

    def test_last_element_returns_last(self):
        """The last_element function should return the last element."""
        import lesson

        result = lesson.last_element([1, 2, 3])
        self.assertEqual(result, 3)

    def test_last_element_with_strings(self):
        """The last_element function should work with string lists."""
        import lesson

        result = lesson.last_element(["apple", "banana", "cherry"])
        self.assertEqual(result, "cherry")

    def test_length_returns_count(self):
        """The length function should return the list length."""
        import lesson

        result = lesson.length([1, 2, 3, 4])
        self.assertEqual(result, 4)

    def test_length_empty_list(self):
        """The length function should return 0 for empty list."""
        import lesson

        result = lesson.length([])
        self.assertEqual(result, 0)


if __name__ == "__main__":
    unittest.main()