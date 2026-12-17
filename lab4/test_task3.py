import unittest
from task3 import is_prime


class TestIsPrime(unittest.TestCase):
    def test_edge_cases(self):
        self.assertFalse(is_prime(-17))
        self.assertFalse(is_prime(-1))
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))

    def test_small_primes(self):
        for num in [2, 3, 5, 7, 11, 13, 17, 19, 23]:
            with self.subTest(num=num):
                self.assertTrue(is_prime(num))

    def test_composite_numbers(self):
        for num in [4, 6, 8, 9, 15, 25, 49, 100, 121]:
            with self.subTest(num=num):
                self.assertFalse(is_prime(num))

    def test_large_primes(self):
        self.assertTrue(is_prime(104729))
        self.assertTrue(is_prime(1000000007))
        self.assertTrue(is_prime(2147483647))  # 2**31 - 1

    def test_large_composites(self):
        self.assertFalse(is_prime(1000000008))
        self.assertFalse(is_prime(104729 * 104729))


if __name__ == "__main__":
    unittest.main()