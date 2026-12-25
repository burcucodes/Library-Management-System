
import unittest

from library_app.book import Book, Novel, Magazine
from library_app.user import User


class TestBook(unittest.TestCase):

    def setUp(self):
        self.book = Book(
            "B001",
            "The Hobbit",
            "J.R.R. Tolkien",
            1937
        )
        self.user = User("Alice", "pass123")

    def test_create_book(self):
        self.assertEqual(self.book.book_id, "B001")
        self.assertEqual(self.book.title, "The Hobbit")
        self.assertEqual(self.book.author, "J.R.R. Tolkien")
        self.assertEqual(self.book.publication_year, 1937)
        self.assertFalse(self.book.is_borrowed)
        self.assertIsNone(self.book.borrowed_by)

    def test_book_id_cannot_be_empty(self):
        with self.assertRaises(ValueError):
            Book("", "Title", "Author", 2020)

    def test_title_cannot_be_empty(self):
        with self.assertRaises(ValueError):
            Book("B001", " ", "Author", 2020)

    def test_author_cannot_be_empty(self):
        with self.assertRaises(ValueError):
            Book("B001", "Title", "", 2020)

    def test_book_id_must_be_string(self):
        with self.assertRaises(TypeError):
            Book(123, "Title", "Author", 2020)

    def test_publication_year_must_be_integer(self):
        with self.assertRaises(TypeError):
            Book("B001", "Title", "Author", "2020")

    def test_publication_year_must_be_positive(self):
        with self.assertRaises(ValueError):
            Book("B001", "Title", "Author", 0)

    def test_borrow_book(self):
        result = self.book.borrow(self.user)

        self.assertTrue(result)
        self.assertTrue(self.book.is_borrowed)
        self.assertIs(self.book.borrowed_by, self.user)

    def test_cannot_borrow_already_borrowed_book(self):
        self.book.borrow(self.user)
        another_user = User("Bob", "secret456")

        result = self.book.borrow(another_user)

        self.assertFalse(result)
        self.assertIs(self.book.borrowed_by, self.user)

    def test_cannot_borrow_with_none(self):
        result = self.book.borrow(None)

        self.assertFalse(result)
        self.assertFalse(self.book.is_borrowed)

    def test_return_book(self):
        self.book.borrow(self.user)

        result = self.book.return_book()

        self.assertTrue(result)
        self.assertFalse(self.book.is_borrowed)
        self.assertIsNone(self.book.borrowed_by)

    def test_cannot_return_available_book(self):
        result = self.book.return_book()

        self.assertFalse(result)

    def test_show_info(self):
        result = self.book.show_info()

        self.assertIn("B001", result)
        self.assertIn("The Hobbit", result)
        self.assertIn("Available", result)

    def test_to_dict(self):
        result = self.book.to_dict()

        self.assertEqual(result["type"], "book")
        self.assertEqual(result["book_id"], "B001")
        self.assertEqual(result["title"], "The Hobbit")
        self.assertEqual(result["author"], "J.R.R. Tolkien")
        self.assertEqual(result["publication_year"], 1937)
        self.assertFalse(result["is_borrowed"])
        self.assertIsNone(result["borrowed_by"])

    def test_from_dict(self):
        restored = Book.from_dict(self.book.to_dict())

        self.assertIsInstance(restored, Book)
        self.assertEqual(restored.book_id, "B001")
        self.assertEqual(restored.title, "The Hobbit")


class TestNovel(unittest.TestCase):

    def setUp(self):
        self.novel = Novel(
            "N001",
            "1984",
            "George Orwell",
            1949,
            "Dystopia"
        )

    def test_create_novel(self):
        self.assertEqual(self.novel.genre, "Dystopia")
        self.assertEqual(self.novel.title, "1984")

    def test_genre_cannot_be_empty(self):
        with self.assertRaises(ValueError):
            Novel("N001", "1984", "George Orwell", 1949, "")

    def test_novel_show_info(self):
        result = self.novel.show_info()

        self.assertIn("Novel", result)
        self.assertIn("Dystopia", result)
        self.assertIn("1984", result)

    def test_novel_to_dict(self):
        result = self.novel.to_dict()

        self.assertEqual(result["type"], "novel")
        self.assertEqual(result["genre"], "Dystopia")

    def test_novel_from_dict(self):
        restored = Book.from_dict(self.novel.to_dict())

        self.assertIsInstance(restored, Novel)
        self.assertEqual(restored.genre, "Dystopia")


class TestMagazine(unittest.TestCase):

    def setUp(self):
        self.magazine = Magazine(
            "M001",
            "Science",
            "Editorial Team",
            2026,
            4
        )

    def test_create_magazine(self):
        self.assertEqual(self.magazine.issue, 4)
        self.assertEqual(self.magazine.title, "Science")

    def test_issue_must_be_integer(self):
        with self.assertRaises(TypeError):
            Magazine("M001", "Science", "Editorial Team", 2026, "4")

    def test_issue_must_be_positive(self):
        with self.assertRaises(ValueError):
            Magazine("M001", "Science", "Editorial Team", 2026, 0)

    def test_magazine_show_info(self):
        result = self.magazine.show_info()

        self.assertIn("Magazine", result)
        self.assertIn("Issue: 4", result)
        self.assertIn("Science", result)

    def test_magazine_to_dict(self):
        result = self.magazine.to_dict()

        self.assertEqual(result["type"], "magazine")
        self.assertEqual(result["issue"], 4)

    def test_magazine_from_dict(self):
        restored = Book.from_dict(self.magazine.to_dict())

        self.assertIsInstance(restored, Magazine)
        self.assertEqual(restored.issue, 4)


class TestBookBorrower(unittest.TestCase):

    def test_from_dict_restores_borrower_reference(self):
        user = User("Alice", "pass123")
        novel = Novel(
            "N001",
            "1984",
            "George Orwell",
            1949,
            "Dystopia"
        )

        novel.borrow(user)

        restored = Book.from_dict(
            novel.to_dict(),
            users_by_name={"Alice": user}
        )

        self.assertTrue(restored.is_borrowed)
        self.assertIs(restored.borrowed_by, user)

    def test_borrowed_by_must_have_name(self):
        book = Book("B001", "Title", "Author", 2020)

        with self.assertRaises(TypeError):
            book.borrowed_by = "Alice"


if __name__ == "__main__":
    unittest.main()
