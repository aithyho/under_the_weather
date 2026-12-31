import unittest
from query import get_runs


class TestGetRuns(unittest.TestCase):
    def test_only_runs(self):
        df = get_runs()
        self.assertTrue((df["activity_type"] == "Run").all())


if __name__ == "__main__":
    unittest.main()