import unittest
from unittest.mock import patch, MagicMock

from database_search import search_users, User


class DatabaseSearchTest(unittest.TestCase):

    @patch("database_search.create_engine")
    def test_found(self, create_engine_mock):
        rs_mock = MagicMock()
        rs_mock.fetchall.return_value = [
            (1, "Alice", "alice@example.com"),
            (2, "Alicia", "alicia@example.com"),
        ]

        con_mock = MagicMock()
        con_mock.execute.return_value = rs_mock

        engine_mock = MagicMock()
        engine_mock.connect.return_value.__enter__.return_value = con_mock

        create_engine_mock.return_value = engine_mock

        result = search_users("Ali")

        self.assertEqual(2, len(result))
        self.assertEqual(User(id=1, name="Alice", email="alice@example.com"), result[0])
        self.assertEqual(User(id=2, name="Alicia", email="alicia@example.com"), result[1])

    @patch("database_search.create_engine")
    def test_not_found(self, create_engine_mock):
        rs_mock = MagicMock()
        rs_mock.fetchall.return_value = []

        con_mock = MagicMock()
        con_mock.execute.return_value = rs_mock

        engine_mock = MagicMock()
        engine_mock.connect.return_value.__enter__.return_value = con_mock

        create_engine_mock.return_value = engine_mock

        result = search_users("Nobody")

        self.assertEqual([], result)


if __name__ == "__main__":
    unittest.main()
