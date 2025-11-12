class Borrower:
    def __init__(self, name , contact , membership_id):
        self.name = name
        self.contact = contact
        self.membership_id = membership_id
        self.borrowed_books = []

    def update_name(self, new_name):
        self.name = new_name
    
    def update_contact(self, new_contact):
        self.contact = new_contact 
    
    def update_membership_id(self, new_membership_id):
        self.membership_id = new_membership_id 

    def display_info(self):
        print(f'Name : {self.name}')
        print(f'Contact : {self.contact}')
        print(f'Membership ID : {self.membership_id}')
