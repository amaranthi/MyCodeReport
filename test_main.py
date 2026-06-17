import unittest
from file_report import LaporanFile
from main import hitung_jarak


class TestMyCodeReport(unittest.TestCase):

    def test_hitung_jarak(self):
        file1 = LaporanFile("a.py", 100, 5)
        file2 = LaporanFile("b.py", 100, 5)

        self.assertEqual(
            hitung_jarak(file1, file2),
            0
        )


if __name__ == "__main__":
    unittest.main()