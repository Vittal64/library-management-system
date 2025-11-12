class Book:
    def __init__(self, title , author , ISBN , genre , quantity):
        self.title = title
        self.author = author
        self.ISBN = ISBN 
        self.genre = genre 
        self.quantity = quantity 

    def update_title(self, new_title):
        self.title = new_title

    def update_author(self, new_author):
        self.author = new_author

    def update_ISBN(self , new_ISBN):
        self.ISBN = new_ISBN

    def update_genre(self, new_genre):
        self.genre = new_genre

    def update_quantity(self, new_quantity):
        if(new_quantity >= 0):
            self.quantity = new_quantity
        else:
            print('quantity cannot be negative')

    def display_info(self):
        print(f'Title : {self.title}')
        print(f'Author : {self.author}')
        print(f'ISBN : {self.ISBN}')
        print(f'Genre : {self.genre}')
        print(f'Quantity : {self.quantity}')