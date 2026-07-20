import unittest

from freezegun import freeze_time

from time_greeting import get_greeting, MORNING, AFTERNOON, EVENING


class TimeGreetingTest(unittest.TestCase):

    @freeze_time("2026-07-16 09:00:00")
    def test_morning(self):
        self.assertEqual(MORNING, get_greeting())

    @freeze_time("2026-07-16 14:30:00")
    def test_afternoon(self):
        self.assertEqual(AFTERNOON, get_greeting())

    @freeze_time("2026-07-16 23:59:59")
    def test_evening(self):
        self.assertEqual(EVENING, get_greeting())

    @freeze_time("2026-07-16 12:00:00")
    def test_noon_boundary(self):
        self.assertEqual(AFTERNOON, get_greeting())


if __name__ == "__main__":
    unittest.main()
