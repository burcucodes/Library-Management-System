from pathlib import Path
from library_app.book import Magazine, Novel
from library_app.library import Library
from library_app.user import User

DATA_FILE = Path("data/library.json")


def seed_catalog(library: Library) -> None:
    if library.books:
        return
    library.add_book(Novel("B001", "Dune", "Frank Herbert", 1965, "Science Fiction"))
    library.add_book(Magazine("B002", "Science", "Editorial Team", 2026, 4))


def load_initial_library() -> Library:
    library = Library("Community Library")
    if not DATA_FILE.exists():
        seed_catalog(library)
        return library
    library.load(str(DATA_FILE))
    return library


def auth_menu(library: Library):
    while True:
        print("\n1 - Giriş yap\n2 - Hesap oluştur\n0 - Çık")
        choice = input("Seçim: ").strip()
        if choice == "0":
            return None
        if choice not in {"1", "2"}:
            print("Geçersiz seçim.")
            continue

        name = input("Kullanıcı adı: ").strip()
        password = input("Parola: ").strip()

        if choice == "1":
            user = library.login(name, password)
            if user is not None:
                return user
            print("Kullanıcı adı veya parola hatalı.")
        else:
            user = User(name, password)
            if library.add_user(user):
                print("Hesap oluşturuldu.")
                return user
            print("Hesap oluşturulamadı.")


def run_menu(library: Library, user: User) -> None:
    while True:
        print(
            "\n1 - Tüm kitapları listele"
            "\n2 - Kitap ödünç al"
            "\n3 - Kitap iade et"
            "\n4 - Ödünç aldığım kitapları göster"
            "\n5 - Kaydet ve çık"
        )
        choice = input("Seçim: ").strip()

        if choice == "1":
            print(library.show_all_books())
        elif choice == "2":
            book = library.get_book(input("Kitap ID: ").strip())
            if book is None:
                print("Kitap bulunamadı.")
            elif user.borrow_book(book):
                print("Kitap ödünç alındı.")
            else:
                print("Kitap ödünç alınamadı.")
        elif choice == "3":
            book = library.get_book(input("Kitap ID: ").strip())
            if book is None:
                print("Kitap bulunamadı.")
            elif user.return_book(book):
                print("Kitap iade edildi.")
            else:
                print("Bu kitap sizde değil.")
        elif choice == "4":
            print(user.list_borrowed_books())
        elif choice == "5":
            try:
                library.save(str(DATA_FILE))
            except Exception as exc:
                print(f"Kayıt başarısız, çıkılmadı: {exc}")
                continue
            print("Kaydedildi.")
            break
        else:
            print("Geçersiz seçim.")


def main() -> None:
    try:
        library = load_initial_library()
    except Exception as exc:
        print(f"Veri yüklenemedi: {exc}")
        return

    user = auth_menu(library)
    if user is not None:
        run_menu(library, user)


if __name__ == "__main__":
    main()