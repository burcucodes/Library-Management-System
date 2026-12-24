from . import storage

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
        self.users = []
    

    def add_book(self, book):
        if not book.book_id:
            return False
        
        for b in self.books:
            if b.book_id == book.book_id:
                return False
        
        self.books.append(book)
        return True
    

    def add_user(self, user):
        if not user.name.strip():
            return False
    
        for u in self.users:
            if u.name.casefold() == user.name.casefold():
                return False 

        self.users.append(user)
        return True


        def get_book(self, book_id):
            for b in self.books:
                if b.book_id == book_id:
                    return b
            return None
        

        def get_users(self, name):
            for u in self.users:
                if u.name.strip().casefold() == name.strip().casefold():
                    return u 
            return None
        

        def show_all_books(self):
            for b in self.books:
                print(b.show_info())
        

        def login(self, name, password):
            u = self.get_users(name)

            if u and u.password == password:
                return u
            return None
        

        def save(self, file):
            storage.save_library(self, file)
        
        def load(self, file):
            storage.load_library(self, file)

    
