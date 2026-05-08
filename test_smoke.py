import unittest

from pylearn.project import find_project_root, iter_lessons


class ProjectSmokeTest(unittest.TestCase):
    def test_curriculum_has_release_floor(self):
        root = find_project_root()
        self.assertGreaterEqual(len(iter_lessons(root)), 24)


if __name__ == "__main__":
    unittest.main()
