from src.library import Library 
from src.book import Book
from src.borrower import Borrower

def main():
    Library = Library()
    print('Library Management System')
    print("""
   1. Add Book,
   2. Remove Book,
   3. Check Book Availability,
   4. Register Borrower,
   5. Remove Borrower,
   6. Check Borrower Registration,
   7. Borrow Book,
   8. Return Book,
   9. Search Book,
   10. Overdue Books,
   11. Exit
""")
    input = input('Enter your choice:')
    if (input == '1'):
        title = input('Enter book title:')
        author = input('Enter book author:')
        ISBN = input('Enter book ISBN:')
        genre = input('Enter book genre:')
        quantity = int(input('Enter book quantity:'))
        book = Book(title, author, ISBN , genre , quantity)
        Library.add_book(book)

    elif (input == '2'):
        try:
            ISBN = input('Enter book ISBN to remove:')
        except Exception as e:
            print('Invalid ISBN format')
        result = Library.remove_book(ISBN)
        if result == True:
            print('Book removed from the library')
        else:
            print('Book is not in the library')
    
    elif (input == '3'):
        try:
            ISBN = input('Enter book ISBN to remove:')
        except Exception as e:
            print('Invalid ISBN format')
        result = Library.is_book_available(ISBN)
        if result == True:
            print('Book is available in the library')
        else:
            print('Book not available in the library')
        
    elif (input == '4'):
        name  = input('Enter borrower name:')
        contact = input('Enter contact:')
        membership_id = input('Enter membership ID:')
        borrower = Borrower(name, contact, membership_id)
        Library.register_borrower(borrower)

    elif (input == '5'):
        membership_id = input('Enter membership ID to remove borrower:')
        result = Library.remove_borrower(membership_id)
        if result == True:
            print('Borrower removed from the library system')
        else:
            print('Borrower not found in the library system')
    
    elif (input == '6'):
        membership_id = input('Enter membership ID to check registration:')
        result = Library.is_borrower_registered(membership_id)
        if result == True:
            print('Borrower is registered in the library system')
        else:
            print('Borrower is not registered in the library system')
    
    elif (input == '7'):
        membership_id = input('Enter membership ID:')
        try:
            ISBN = input('Enter book ISBN to remove:')
        except Exception as e:
            print('Invalid ISBN format')
        result = Library.borrow_book(membership_id,ISBN)
        if result == True:
            print('Book borrowed successfully')
        else:
            print('Failed to borrow book')
        
    elif (input == '8'):
        membership_id = input('Enter membership ID:')
        try:
            ISBN = input('Enter book ISBN to remove:')
        except Exception as e:
            print('Invalid ISBN format')
        result = Library.return_book(membership_id,ISBN)
        if result == True:
            print('Book returned successfully')
        else:
            print('Failed to return book')

    elif (input == '9'):
        title = input('Enter book title to search:')
        author = input('Enter book author to search:')
        genre = input('Enter book genre to search:')
        result = Library.search_books(title,author,genre)
        if result == True:
            print('Books found matching the criteria')
        else:
            print('No books found matching the criteria')
    
    elif (input == '10'):
        result = Library.overdue_books()
        if (len(result) == 0):
            print('No overdue books')
        else:
            print(result)

    elif (input == '11'):
        print('thanks for using the library management system')
    else:
        print('Invalid Input. please try again.')
    
    if __name__ == '__main__':
        main()
