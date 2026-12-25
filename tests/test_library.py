
import unittest
from unittest.mock import patch

from library_app.book import Book, Novel, Magazine
from library_app.library import Library
from library_app.user import User


class TestLibrary(unittest.TestCase):

    def setUp(self):
        self.library = Library("Community Library")

        self.novel = Novel(
            "N001",
            "1984",
            "George Orwell",
            1949,
            "Dystopia"
        )

        self.magazine = Magazine(
            "M001",
            "Science",
            "Editorial Team",
            2026,
            4
        )

        self.user = User("Alice", "pass123")

    def test_create_library(self):
        self.assertEqual(self.library.name, "Community Library")
        self.assertEqual(self.library.books, [])
        self.assertEqual(self.library.users, [])

    def test_add_book(self):
        result = self.library.add_book(self.novel)

        self.assertTrue(result)
        self.assertIn(self.novel, self.library.books)

    def test_add_magazine(self):
        result = self.library.add_book(self.magazine)

        self.assertTrue(result)
        self.assertIn(self.magazine, self.library.books)

    def test_cannot_add_duplicate_book_id(self):
        self.library.add_book(self.novel)

        duplicate_book = Book(
            "N001",
            "Another Book",
            "Another Author",
            2020
        )

        result = self.library.add_book(duplicate_book)

        self.assertFalse(result)
        self.assertEqual(len(self.library.books), 1)

    def test_duplicate_book_id_is_case_insensitive(self):
        self.library.add_book(self.novel)

        duplicate_book = Book(
            "n001",
            "Another Book",
            "Another Author",
            2020
        )

        result = self.library.add_book(duplicate_book)

        self.assertFalse(result)

    def test_get_book(self):
        self.library.add_book(self.novel)

        result = self.library.get_book("N001")

        self.assertIs(result, self.novel)

    def test_get_book_is_case_insensitive(self):
        self.library.add_book(self.novel)

        result = self.library.get_book("n001")

        self.assertIs(result, self.novel)

    def test_get_nonexistent_book(self):
        result = self.library.get_book("UNKNOWN")

        self.assertIsNone(result)

    def test_add_user(self):
        result = self.library.add_user(self.user)

        self.assertTrue(result)
        self.assertIn(self.user, self.library.users)

    def test_cannot_add_user_with_empty_name(self):
        user = User(" ", "pass123")

        result = self.library.add_user(user)

        self.assertFalse(result)
        self.assertNotIn(user, self.library.users)

    def test_cannot_add_user_with_empty_password(self):
        user = User("Bob", " ")

        result = self.library.add_user(user)

        self.assertFalse(result)

    def test_cannot_add_duplicate_username(self):
        self.library.add_user(self.user)

        another_user = User("Alice", "different123")

        result = self.library.add_user(another_user)

        self.assertFalse(result)
        self.assertEqual(len(self.library.users), 1)

    def test_duplicate_username_is_case_insensitive(self):
        self.library.add_user(self.user)

        another_user = User("alice", "different123")

        result = self.library.add_user(another_user)

        self.assertFalse(result)

    def test_get_user(self):
        self.library.add_user(self.user)

        result = self.library.get_user("Alice")

        self.assertIs(result, self.user)

    def test_get_user_is_case_insensitive(self):
        self.library.add_user(self.user)

        result = self.library.get_user("alice")

        self.assertIs(result, self.user)

    def test_get_nonexistent_user(self):
        result = self.library.get_user("Unknown")

        self.assertIsNone(result)

    def test_login_success(self):
        self.library.add_user(self.user)

        result = self.library.login("Alice", "pass123")

        self.assertIs(result, self.user)

    def test_login_with_wrong_password(self):
        self.library.add_user(self.user)

        result = self.library.login("Alice", "wrongpass")

        self.assertIsNone(result)

    def test_login_with_unknown_username(self):
        result = self.library.login("Unknown", "pass123")

        self.assertIsNone(result)

    def test_show_all_books(self):
        self.library.add_book(self.novel)
        self.library.add_book(self.magazine)

        result = self.library.show_all_books()

        self.assertIn("1984", result)
        self.assertIn("Science", result)

    def test_show_all_books_when_library_is_empty(self):
        result = self.library.show_all_books()

        self.assertEqual(
            result,
            "There are no books in the library."
        )

    @patch("library_app.library.storage.save_library")
    def test_save_library(self, mock_save):
        self.library.save("library.json")

        mock_save.assert_called_once_with(
            self.library,
            "library.json"
        )

    @patch("library_app.library.storage.load_library")
    def test_load_library(self, mock_load):
        self.library.load("library.json")

        mock_load.assert_called_once_with(
            self.library,
            "library.json"
        )


if __name__ == "__main__":
    unittest.main()
