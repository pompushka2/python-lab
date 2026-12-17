import unittest
from task2 import find_common_elements


class TestFindCommonElements(unittest.TestCase):
    def test_common_elements_preserve_order(self):
        self.assertEqual(find_common_elements([1, 2, 3, 4], [3, 1, 5]), [1, 3])

    def test_disjoint_lists(self):
        self.assertEqual(find_common_elements([2, 3, 4, "tr"], [5, 7, 11, "yyyy"]), [])

    def test_empty_lists(self):
        self.assertEqual(find_common_elements([], [1, 2, 3]), [])
        self.assertEqual(find_common_elements([1, 2, 3], []), [])
        self.assertEqual(find_common_elements([], []), [])

    def test_duplicates(self):
        self.assertEqual(
            find_common_elements([1, 2, 2, 3, 2, 4], [2, 2, 4, 4, 2]),
            [2, 4],
        )


if __name__ == "__main__":
    unittest.main()