import os

from library_app.book import Book, Novel, Magazine
from library_app.user import User
from library_app.library import Library

DATA_FILE = os.path.join("data", "library.json")


def create_sample_library():
    library = Library("Community Library")
    library.add_book(Novel("B001", "Dune", "Frank Herbert", 1965, "Science Fiction"))
    library.add_book(Magazine("B002", "Science", "Editorial Team", 2026, 4))
    library.add_book(Book("B003", "Clean Code", "Robert C. Martin", 2008))
    return library


def load_library(path):
    if not os.path.exists(path):
        print("No saved data found. Starting with a sample catalog.")
        return create_sample_library()
    library = Library("Community Library")
    library.load(path)
    return library


def login_screen(library):
    while True:
        print("\n1 - Log in\n2 - Create account\n0 - Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            # TODO: ask name + password, call library.login(...)
            # returns User or None -> print message
            pass
        elif choice == "2":
            # TODO: ask name + password, create User(name, password),
            # call library.add_user(user) -> True: return user, False: print message
            pass
        elif choice == "0":
            return None
        else:
            print("Invalid choice, please try again.")


def borrow_flow(library, user):
    # TODO: show library.show_all_books(), ask for a book ID,
    # book = library.get_book(book_id) -> None: "Book not found"
    # user.borrow_book(book) -> True/False -> print message
    pass


def return_flow(library, user):
    # TODO: show user.list_borrowed_books(), ask for a book ID,
    # get_book, then user.return_book(book) -> True/False -> message
    pass


def save_library(library, path):
    try:
        library.save(path)
    except (OSError, ValueError) as error:
        print(f"Could not save: {error}")
        return False
    print("Data saved. Goodbye!")
    return True


def main_menu(library, user):
    while True:
        print("\n1 - List all books\n2 - Borrow a book\n3 - Return a book")
        print("4 - Show my borrowed books\n5 - Save and exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            print(library.show_all_books())
        elif choice == "2":
            borrow_flow(library, user)
        elif choice == "3":
            return_flow(library, user)
        elif choice == "4":
            print(user.list_borrowed_books())
        elif choice == "5":
            if save_library(library, DATA_FILE):
                return
        else:
            print("Invalid choice, please enter 1-5.")


def main():
    try:
        library = load_library(DATA_FILE)
    except (OSError, ValueError) as error:
        print(f"Could not load data: {error}")
        return
    try:
        user = login_screen(library)
        if user is not None:
            main_menu(library, user)
    except (KeyboardInterrupt, EOFError):
        print("\nExiting without saving.")


if __name__ == "__main__":
    main()