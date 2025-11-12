import datetime
from src.book import Book 
from src.borrower import Borrower

class Library:
    def __init__(self):
        self.books = []
        self.borrowers = []
    
    def add_book(self, book):
        if book not in self.books:
            self.books.append(book)
        else:
            print('Book already exists in the library')

    def remove_book(self, ISBN):
        for book in self.books:
            if book.ISBN == ISBN:
                self.books.remove(book)
                return True 
        return False 
        
    def is_book_available(self, ISBN):
        for book in self.books:
            if book.ISBN == ISBN and book.quantity > 0: 
                return True 
        return False
    
    def add_borrower(self , borrower):
        if borrower not in self.borrowers:
            self.borrowers.append(borrower)
        else:
            print('borrower already exists in the library system')
    
    def remove_borrower(self , membership_id):
        for borrower in self.borrowers:
            if borrower.membership_id == membership_id:
                self.borrowers.remove(borrower)
                return True
        return False
    
    def is_borrower_registered(self , membership_id):
        for borrower in self.borrowers:
            if borrower.membership_id == membership_id:
                print('borrower is registered')
                return True
        print('borrower is not registered')
        return False

    def borrow_book(self , membership_id , ISBN):
        for borrower in self.borrowers:
            if borrower.membership_id == membership_id:
                for book in self.books:
                    if book.ISBN == ISBN and book.quantity > 0:
                        book.quantity -= 1
                        due_date = datetime.datetime.now() + datetime.timedelta(days = 14)
                        borrower.borrowed_books.append((book, due_date))
                        return True 
        return False 
    
    def return_book(self , membership_id , ISBN):
        for borrower in self.borrowers:
            if borrower.membership_id == membership_id:
                for borrowed in borrower.borrowed_books:
                    book , due_date = borrowed
                    if book.ISBN == ISBN:
                        book.quantity += 1 
                        borrower.borrowed_books.remove(borrowed)
                        return True 
        return False 
    
    def search_books(self, title , author , genre):
        length = len(self.books)
        i = 0
        for book in self.books:
            if (book.title == title or book.author == author or book.genre == genre):
                return True
                i += 1 
        return False 

    def overdue_books(self):
        overdue_list = []
        current_date = datetime.datetime.now()
        for borrower in self.borrowers:
            for borrowed in borrower.borrowed_books:
                book , due_date = borrowed
                if current_date > due_date:
                    overdue_list.append((borrower, book , due_date))
        return overdue_list 


            
                
    
    
        

    
