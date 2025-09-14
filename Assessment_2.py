import random

#   PS: This assessment was extremely difficult and I feel I was not ready for it...
#   My code is missing a lot of features, and the final result is far away of my expected result...
#   The more I tried to implement functions, more confused I got...
#   So, at 2am, I gave up...
#   Hope you are in good mood when marking the assessment :) 


BOOK_TYPES = ("Fiction", "Non-Fiction", "Sci-Fi", "Mystery", "Biography")
ROLE_TYPES = ("Admin", "Common")

#NORMALISATIONS FOR BOOK AND ROLE TYPE (they help to keep standard on classes)
def _normalise_book_type(value: str) -> str:
    if not isinstance(value, str):
        raise ValueError("book_type must be a string.")

    v = value.strip().lower().replace("_", "-").replace(" ", "-")
    mapping = {
        "fiction": "Fiction",
        "non-fiction": "Non-Fiction",
        "sci-fi": "Sci-Fi",
        "mystery": "Mystery",
        "biography": "Biography",
    }
    if v not in mapping:
        raise ValueError(f"Invalid book type: {value}. "
                         f"Use one of this: {', '.join(BOOK_TYPES)}")

    return mapping[v]

def _normalise_role_type(value: str) -> str:
    if not isinstance(value, str):
        raise ValueError("role must be a string.")

    r = value.strip().lower().replace("_", "-").replace(" ", "-")
    mapping = {
        "admin": "Admin",
        "common": "Common",
    }
    if r not in mapping:
        raise ValueError(f"Invalid user type: {value}. "
                         f"Try one of this: {', '.join(ROLE_TYPES)}")

    return mapping[r]

class StockError(Exception):
    pass

class Book:
    def __init__(self, book_id, title, author, price, quantity, book_type):
        self.__book_id = int(book_id)
        self.__title = title
        self.__author = author
        self.__book_type = _normalise_book_type(book_type)
        self.__price = float(price)
        self.__quantity = int(quantity)

    #Getters
    def getId(self):
        return self.__book_id

    def getTitle(self):
        return self.__title

    def getAuthor(self):
        return self.__author

    def getPrice(self):
        return self.__price

    def getQuantity(self):
        return self.__quantity

    def getType(self):
        return self.__book_type

    #Setters
    def setPrice(self, new_price):
        if not isinstance(new_price, (int, float)) or new_price <= 0:
            raise ValueError("Invalid price, Use a number > 0.")
        self.__price = float(new_price)

    def set_book_Quantity(self, new_quantity):
        if not isinstance(new_quantity, int) or new_quantity < 0:
            raise ValueError("Invalid quantity. Use an integer number >= O.")
        self.__quantity = new_quantity

    #Methods
    def __repr__(self):
        return f"Book ID: {self.__book_id}, Book Title: {self.__title}, Author: {self.__author}, Type: {self.__book_type}, Price: {self.__price:.2f}, Quantity in Stock: {self.__quantity}"

    def increaseStock(self, qty):
        if not isinstance(qty, int) or qty <= 0:
            raise ValueError("qty must be integer number > 0.")
        new_total = self.getQuantity() + qty
        self.set_book_Quantity(new_total)
        return new_total

    def decreaseStock(self, qty):
        if not isinstance(qty, int) or qty <= 0:
            raise ValueError("qty must be integer number > 0.")
        current = self.getQuantity()
        if qty > current:
            raise StockError("Insufficient stock.")
        new_total = current - qty  # can be 0
        self.set_book_Quantity(new_total)
        return new_total


#Initial book list (it helps the admin user to execute some functions)
catalogue = [
    Book(104, "Dune", "Frank Herbert", 29.90, 12, "Sci-Fi"),
    Book(237, "1984", "George Orwell", 19.95, 20, "Fiction"),
    Book(318, "Sapiens", "Yuval Noah Harari", 34.00, 15, "Non-Fiction"),
    Book(429, "The Girl with the Dragon Tattoo", "Stieg Larsson", 22.50, 9, "Mystery"),
    Book(503, "The Diary of a Young Girl", "Anne Frank", 18.00, 14, "Biography"),
    Book(642, "The Hobbit", "J. R. R. Tolkien", 24.99, 25, "Fiction"),
    Book(771, "Atomic Habits", "James Clear", 28.00, 18, "Non-Fiction"),
    Book(885, "The Martian", "Andy Weir", 26.50, 10, "Sci-Fi"),
    Book(936, "Gone Girl", "Gillian Flynn", 21.00, 11, "Mystery"),
    Book(102, "Becoming", "Michelle Obama", 27.50, 13, "Biography"),
]

# THE FUNCTIONS BELOW ARE CALLED IN SOME FUNCTIONS AS LITTLE HELPERS

#used when admin_user is adding a new book
def _find_book_by_title(catalogue_list, title: str):
    title = title.strip().lower()
    for book in catalogue_list:
        if book.getTitle().strip().lower() == title:
            return book
    return None

#called when need to search a book on the catalog using book_id
def _find_book_by_id(catalogue_list, book_id: int):
    for book in catalogue_list:
        if hasattr(book, "getId") and book.getId() == book_id:
            return book
    return None

#used to assign an ID to order object
def _gen_order_id(orders) -> str:
    return f"ORD-{len(orders) + 1:04d}"

class User:
    def __init__(self, first_name, last_name, username, email, password, role):
        self.__first_name = first_name
        self.__last_name = last_name
        self.__username = username
        self.__email = email
        self.__password = password
        self.__role = _normalise_role_type(role)

    #Getters
    def getFirstName(self):
        return self.__first_name

    def getLastName(self):
        return self.__last_name

    def getUsername(self):
        return self.__username

    def getEmail(self):
        return self.__email

    def getRole(self):
        return self.__role


    #Setters
    def setEmail(self, new_email):
        if not isinstance(new_email, str) or "@" not in new_email:
            raise ValueError("Invalid Email.")
        self.__email = new_email.strip().lower()

    def setPassword(self, new_password):
        if not isinstance(new_password, str) or len(new_password) < 6:
            raise ValueError("Invalid password (min. 6 characters).")
        self.__password = new_password

    #Methods
    def __repr__(self):
        return f"Username: {self.__username}, First Name: {self.__first_name}, Last Name: {self.__last_name}, Email: {self.__email}"

    def isAdmin(self) -> bool:
        return self.__role == "Admin"

    ##Common user methods
    def order_book(self, catalogue_list, orders, book_id, quantity_ordered, order_id=None):

        try:
            bid = int(book_id)
        except (TypeError, ValueError):
            raise ValueError("book_id must be an integer.")

        if not isinstance(quantity_ordered, int) or quantity_ordered <= 0:
            raise ValueError("quantity_ordered must be an integer > 0.")

        #Find the book in catalogue
        book = _find_book_by_id(catalogue, bid)
        if book is None:
            raise ValueError(f"Book with id {book_id} not found.")

        book.decreaseStock(quantity_ordered)

        #Create and record the order
        oid = order_id or _gen_order_id(orders)
        new_order = Order(oid, self, book, quantity_ordered)

        orders.append(new_order)
        print (f"Order #{oid} created.")
        return new_order


class Admin(User):
    def __init__(self, first_name, last_name, username, email, password):
        super().__init__(first_name, last_name, username, email, password, role="Admin")
        self._catalogue = catalogue

    #ADMIN ONLY METHODS:
    #Add new book to catalogue
    def addBook(self,  catalogue_list, title, author, price, quantity, book_type, book_id=None):
        if not self.isAdmin():
            raise PermissionError("Admins only.")

        #Avoid duplicated entry
        if _find_book_by_title(catalogue, title) is not None:
            raise ValueError(f"Book '{title}' already exists.")

        #Assign random id to book
        if book_id is None:
            while True:
                candidate = random.randint(0, 1000)
                if _find_book_by_id(catalogue_list, candidate) is None:
                    book_id = candidate
                    break

        #Create the new book
        new_book = Book(book_id, title, author, price, quantity, book_type)
        catalogue_list.append(new_book)
        return new_book


    #Delete book from catalogue
    def deleteBookById(self, book_id):
        if not self.isAdmin():
            raise PermissionError("Admins only.")

        try:
            bid = int(book_id)
        except (TypeError, ValueError):
            raise ValueError("book_id must be an integer.")

        for idx, book in enumerate(catalogue):
            if book.getId() == bid:
                del catalogue[idx]
                return True
        return False


    #Edit stock (book quantity)
    def changeStock(self, book_search_for_id, new_stock_quantity):
        if not self.isAdmin():
            raise PermissionError("Admins only.")

        try:
            bid = int(book_search_for_id)
        except (TypeError, ValueError):
            raise ValueError("book_id must be an integer.")

        for idx, book in enumerate(catalogue):
            if book.getId() == bid:
                book.set_book_Quantity(new_stock_quantity)
                return True
        return False

    #Edit book_price to the catalogue
    def changePrice(self, book_search_for_id, new_price):
        if not self.isAdmin():
            raise PermissionError("Admins only.")

        try:
            bid = int(book_search_for_id)
        except (TypeError, ValueError):
            raise ValueError("book_id must be an integer.")

        for idx, book in enumerate(catalogue):
            if book.getId() == bid:
                book.setPrice(new_price)
                return True
        return False


class Order:
    def __init__(self, order_id, book, user, quantity):
        self.__order_id = order_id
        self.__book = book
        self.__user = user
        self.__quantity = quantity

    #Getters
    def getOrderId(self):
        return self.__order_id

    def getBook(self):
        return self.__book

    def getUser(self):
        return self.__user

    def getOrderQuantity(self):
        return self.__quantity

    #Setters
    def setOrderQuantity(self, new_quantity):
        if not isinstance(new_quantity, int) or new_quantity < 0:
            raise ValueError("Invalid quantity.")
        self.__quantity = new_quantity

    #Methods
    def __repr__(self):
        return f"Order ID: {self.__order_id}, Book: {self.__book.getBook()}, Customer: {self.__user.getUser()}, Quantity: {self.__quantity}, "

# OUTER CLASS FUNCTIONS - These functions below are called in the interactive menu
# they collect user input and send them to the class functions. The class
# functions receive the input that was sent from here, and execute the operations

def add_book_interactive(admin: Admin, catalogue_list):
    print("*** Adding new book ***")
    title = input("Enter title: ").strip()
    author = input("Enter author: ").strip()
    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))
    book_type = input("Enter type (Fiction/Non-Fiction/Sci-Fi/Mystery/Biography): ").strip()
    print(f"Book: {title} added successfully.")
    return admin.addBook(catalogue_list, title, author, price, quantity, book_type)


def delete_book_interactive(admin: Admin, catalogue_list):
    print("*** Removing book ***")
    book_id = input("Enter book ID: ").strip()
    return admin.deleteBookById(book_id)


def change_stock_interactive(admin: Admin, catalogue_list):
    print("*** Changing stock ***")
    book_search_for_id = input("Enter book ID: ").strip()
    new_stock_quantity = int(input("Enter new stock: "))
    return admin.changeStock(book_search_for_id, new_stock_quantity)


def change_price_interactive(admin: Admin, catalogue_list):
    print("*** Changing price ***")
    book_search_for_id = input("Enter book ID: ").strip()
    new_price = float(input("Enter new price: "))
    return admin.changePrice(book_search_for_id, new_price)


def viewBookList(catalogue_list):
    for book in catalogue_list:
        print(book)


def order_book_interactive(user: User, catalogue_list):
    print("*** Ordering book ***")
    book_search_for_id = input("Enter book ID: ").strip()
    quantity_ordered = int(input("Enter quantity: "))
    return user.order_book(book_search_for_id, quantity_ordered, catalogue_list)


# Welcome message - Displayed when starting the program execution
print("** Welcome to Bookiverse **")

# Initial menu
while True:
    print("Choose your starting option:\n"
          "--> 1 Create Admin user\n"
          "--> 2 Create common user\n")
    try:  # ask user's choice
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    # execute functions according to user's choice
    if choice == 1:
        print("*** Creating your Admin account ***")
        first_name = input("Enter your first name: ")
        last_name = input("Enter your last name: ")
        username = input("Enter your username: ")
        email = input("Enter your email: ")
        password = input("Enter your password: ")
        admin_user = Admin(first_name, last_name, username, email, password)

        print ("*** Admin user created successfully ***")

        while True:
            # Admin menu - only displayed if user chose option 1 on previous menu
            print("Now, choose your admin options: \n"
                  "--> 1 Add new book\n"
                  "--> 2 Delete book\n"
                  "--> 3 Update book price\n"
                  "--> 4 Update book stock\n"
                  "--> 5 View book list\n"
                  "--> 6 Exit\n")

            admin_choice = int(input("Enter your choice: "))

            # This if statements will call the interactive functions
            if admin_choice == 1: #Add new book
                add_book_interactive(admin_user, catalogue)
            elif admin_choice == 2: #Delete book
                delete_book_interactive(admin_user, catalogue)
            elif admin_choice == 3: #Update book price
                change_price_interactive(admin_user, catalogue)
            elif admin_choice == 4: #Update book stock
                change_stock_interactive(admin_user, catalogue)
            elif admin_choice == 5: #View book list
                viewBookList(catalogue)
            elif admin_choice == 6: #Exit
                exit ()
            else:
                print("Invalid input. Please enter a number.")



    # execute functions according to user's choice
    elif choice == 2:
        print("*** Creating your common user ***")
        first_name = input("Enter your first name: ")
        last_name = input("Enter your last name: ")
        username = input("Enter your username: ")
        email = input("Enter your email: ")
        password = input("Enter your password: ")
        common_user = User(first_name, last_name, username, email, password, role="Common")

        print ("*** Common user created successfully ***")


        while True:
            # Display common user menu
            print("Now, choose your common options: \n"
                  "--> 1 View book list\n"
                  "--> 2 Order book\n"
                  "--> 3 Exit software\n")

            common_user_choice = int(input("Enter your choice: "))

            # This if statements will call the interactive functions
            if common_user_choice == 1: #View book list
                viewBookList(catalogue)
            elif common_user_choice == 2: #Order book
                order_book_interactive(common_user, catalogue)
            elif common_user_choice == 3: #Exit software
                exit ()

    # shown if user type invalid option on initial menu
    else:
        print("Invalid input. Please enter a number.")
