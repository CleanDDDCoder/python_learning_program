import unittest
import importlib
import os
import tempfile


class TestErrorsAndFilesLesson(unittest.TestCase):
    """Tests for the errors and files lesson."""

    def setUp(self):
        """Reload the lesson module to get fresh imports."""
        import lesson
        importlib.reload(lesson)

    def test_read_file_content_returns_content(self):
        """The read_file_content function should return file content."""
        import lesson
        import tempfile

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write("Hello, World!")
            temp_path = f.name

        try:
            result = lesson.read_file_content(temp_path)
            self.assertEqual(result, "Hello, World!")
        finally:
            os.unlink(temp_path)

    def test_read_file_content_raises_on_missing_file(self):
        """The read_file_content function should raise FileNotFoundError for missing files."""
        import lesson

        with self.assertRaises(FileNotFoundError):
            lesson.read_file_content("nonexistent_file.txt")

    def test_safe_divide_returns_result(self):
        """The safe_divide function should return the division result."""
        import lesson

        result = lesson.safe_divide(10, 2)
        self.assertEqual(result, 5)

        result = lesson.safe_divide(7, 2)
        self.assertEqual(result, 3.5)

    def test_safe_divide_raises_on_zero(self):
        """The safe_divide function should raise ValueError when dividing by zero."""
        import lesson

        with self.assertRaises(ValueError) as context:
            lesson.safe_divide(10, 0)

        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_parse_int_returns_int(self):
        """The parse_int function should return an integer for valid input."""
        import lesson

        result = lesson.parse_int("42")
        self.assertEqual(result, 42)

        result = lesson.parse_int("0")
        self.assertEqual(result, 0)

    def test_parse_int_returns_none_for_invalid(self):
        """The parse_int function should return None for invalid input."""
        import lesson

        result = lesson.parse_int("abc")
        self.assertIsNone(result)

        result = lesson.parse_int("")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()