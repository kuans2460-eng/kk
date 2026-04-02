import unittest


class SmokeTest(unittest.TestCase):
    def test_basic_truth(self) -> None:
        self.assertTrue(True)


if __name__ == "__main__":
    unittest.main()
