import unittest
from utils import calculate_average


class TestUtils(unittest.TestCase):
    def test_average_with_numbers(self):
        # 正常系のテスト
        self.assertEqual(calculate_average([10, 20, 30]), 20.0)

    def test_average_with_empty_list(self):
        # 異常系（空リスト）のテスト。修正前はここでクラッシュします
        self.assertEqual(calculate_average([]), 0.0)


if __name__ == "__main__":
    unittest.main()
