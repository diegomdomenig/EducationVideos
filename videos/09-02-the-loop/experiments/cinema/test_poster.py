import unittest
from poster import poster_line


class TestPoster(unittest.TestCase):
    def test_late_films(self):
        self.assertEqual(poster_line("Night Train", "22:50", 95), "Night Train 22:50-00:25")
        self.assertEqual(poster_line("The Long Winter", "22:50", 200), "The Long Winter 22:50-02:10")


if __name__ == "__main__":
    unittest.main()
