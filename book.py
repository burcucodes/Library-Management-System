from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from user import User


class Book:
    """Base class representing a library item with property-based validation."""

    def __init__(
        self,
        title: str,
        author: str,
        publication_year: int,
        is_borrowed: bool = False,
        borrowed_by: Optional[str] = None,
    ) -> None:
        # Use properties during initialization so validation rules always apply.
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self._is_borrowed = bool(is_borrowed)
        self.borrowed_by = borrowed_by if self._is_borrowed else None

    # --- Properties ---

    @property
    def title(self) -> str:
        """Return the book title."""
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Title cannot be empty.")
        self._title = cleaned

    @property
    def author(self) -> str:
        """Return the author name."""
        return self._author

    @author.setter
    def author(self, value: str) -> None:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Author cannot be empty.")
        self._author = cleaned

    @property
    def publication_year(self) -> int:
        """Return the publication year."""
        return self._publication_year

    @publication_year.setter
    def publication_year(self, value: int) -> None:
        year = int(value)
        if year <= 0:
            raise ValueError("Publication year must be a positive integer.")
        self._publication_year = year

    @property
    def is_borrowed(self) -> bool:
        """Return whether the book is currently borrowed."""
        return self._is_borrowed

    @is_borrowed.setter
    def is_borrowed(self, value: bool) -> None:
        self._is_borrowed = bool(value)
        # Clear borrower metadata when marked as available.
        if not self._is_borrowed:
            self._borrowed_by = None

    @property
    def borrowed_by(self) -> Optional[str]:
        """Return the name of the user who borrowed the book, if any."""
        return self._borrowed_by

    @borrowed_by.setter
    def borrowed_by(self, value: Optional[str]) -> None:
        if value is None:
            self._borrowed_by = None
            return
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Borrower name cannot be empty.")
        self._borrowed_by = cleaned
        self._is_borrowed = True

    @property
    def info_dict(self) -> dict[str, Any]:
        """Return book metadata and borrowing state as a dictionary."""
        return {
            "type": self.__class__.__name__,
            "title": self.title,
            "author": self.author,
            "publication_year": self.publication_year,
            "is_borrowed": self.is_borrowed,
            "borrowed_by": self.borrowed_by,
        }

    # --- Actions & Serialization ---

    def show_info(self) -> str:
        """Return a human-readable summary string."""
        status = f"Borrowed by {self.borrowed_by}" if self.is_borrowed else "Available"
        return f"{self.title} - {self.author} ({self.publication_year}) [{status}]"

    def borrow(self, user: User) -> bool:
        """Mark the book as borrowed by the given user."""
        if self.is_borrowed:
            return False
        self.borrowed_by = user.name
        return True

    def return_book(self) -> bool:
        """Mark the book as returned and available."""
        if not self.is_borrowed:
            return False
        self.is_borrowed = False
        return True

    def to_dict(self) -> dict[str, Any]:
        """Serialize the book instance for JSON persistence."""
        return self.info_dict

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Book:
        """Deserialize a Book, Novel, or Magazine instance from a dictionary."""
        book_type = data.get("type", "Book")
        common = {
            "title": data["title"],
            "author": data["author"],
            "publication_year": data["publication_year"],
            "is_borrowed": data.get("is_borrowed", False),
            "borrowed_by": data.get("borrowed_by"),
        }
        if book_type == "Novel":
            return Novel(genre=data.get("genre", "General"), **common)
        if book_type == "Magazine":
            return Magazine(issue=data.get("issue", "1"), **common)
        return cls(**common)


class Novel(Book):
    """Subclass representing a novel with a genre property."""

    def __init__(
        self,
        title: str,
        author: str,
        publication_year: int,
        genre: str,
        is_borrowed: bool = False,
        borrowed_by: Optional[str] = None,
    ) -> None:
        super().__init__(title, author, publication_year, is_borrowed, borrowed_by)
        self.genre = genre

    @property
    def genre(self) -> str:
        """Return the novel genre."""
        return self._genre

    @genre.setter
    def genre(self, value: str) -> None:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Genre cannot be empty.")
        self._genre = cleaned

    @property
    def info_dict(self) -> dict[str, Any]:
        """Return novel metadata including genre as a dictionary."""
        data = super().info_dict
        data["genre"] = self.genre
        return data

    def show_info(self) -> str:
        """Return a formatted summary including genre."""
        return f"[Novel | Genre: {self.genre}] {super().show_info()}"


class Magazine(Book):
    """Subclass representing a magazine with an issue property."""

    def __init__(
        self,
        title: str,
        author: str,
        publication_year: int,
        issue: str,
        is_borrowed: bool = False,
        borrowed_by: Optional[str] = None,
    ) -> None:
        super().__init__(title, author, publication_year, is_borrowed, borrowed_by)
        self.issue = issue

    @property
    def issue(self) -> str:
        """Return the magazine issue identifier."""
        return self._issue

    @issue.setter
    def issue(self, value: str) -> None:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Issue cannot be empty.")
        self._issue = cleaned

    @property
    def info_dict(self) -> dict[str, Any]:
        """Return magazine metadata including issue as a dictionary."""
        data = super().info_dict
        data["issue"] = self.issue
        return data

    def show_info(self) -> str:
        """Return a formatted summary including issue."""
        return f"[Magazine | Issue: {self.issue}] {super().show_info()}"