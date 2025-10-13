import datetime

class Book:
    def __init__(self, title, author, category, price, isbn, genre, num_pages, available=True, count=1):
        self.title = title
        self.author = author
        self.category = category
        self.price = price
        self.isbn = isbn
        self.genre = genre
        self.num_pages = num_pages
        self.available = available
        self.count = count

    def increment_count(self):
        self.count += 1


class Magazine:
    def __init__(self, title, author, category, price, issue_number, publication_date, editor, available=True, count=1):
        self.title = title
        self.author = author
        self.category = category
        self.price = price
        self.issue_number = issue_number
        self.publication_date = publication_date
        self.editor = editor
        self.available = available
        self.count = count

    def increment_count(self):
        self.count += 1


class DVD:
    def __init__(self, title, director, duration, genre, price, available=True, count=1):
        self.title = title
        self.director = director
        self.duration = duration
        self.genre = genre
        self.price = price
        self.available = available
        self.count = count

    def increment_count(self):
        self.count += 1


class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.borrowed_books = []
        self.borrowed_magazines = []
        self.borrowed_dvds = []


class Library:
    def __init__(self):
        self.books = []
        self.magazines = []
        self.dvds = []
        self.users = []
        self.load_items_from_file()

    def load_items_from_file(self):
        try:
            with open("library.txt", "r") as file:
                for line in file:
                    data = line.strip().split(',')
                    if data[0] == "Book":
                        title, author, category, price, isbn, genre, num_pages, available, count = (
                            data[1], data[2], data[3], float(data[4]), data[5], data[6],
                            int(data[7]), bool(data[8]), int(data[9])
                        )
                        item = Book(title, author, category, price, isbn, genre, num_pages, available, count)
                        self.books.append(item)
                    elif data[0] == "Magazine":
                        title, author, category, price, available, count, issue_number, publication_date, editor = (
                            data[1], data[2], data[3], float(data[4]), bool(data[5]), int(data[6]),
                            int(data[7]), data[8], data[9]
                        )
                        item = Magazine(title, author, category, price, issue_number, publication_date, editor, available, count)
                        self.magazines.append(item)
                    elif data[0] == "DVD":
                        title, director, duration, genre, price, available, count = (
                            data[1], data[2], data[3], data[4], float(data[5]), bool(data[6]), int(data[7])
                        )
                        item = DVD(title, director, duration, genre, price, available, count)
                        self.dvds.append(item)
        except FileNotFoundError:
            print("Library file not found. Starting with an empty library.")

    def save_items_to_file(self):
        with open("library.txt", "w") as file:
            for item in self.books:
                file.write(f"Book,{item.title},{item.author},{item.category},{item.price},{item.isbn},{item.genre},{item.num_pages},{item.available},{item.count}\n")
            for item in self.magazines:
                file.write(f"Magazine,{item.title},{item.author},{item.category},{item.price},{item.available},{item.count},{item.issue_number},{item.publication_date},{item.editor}\n")
            for item in self.dvds:
                file.write(f"DVD,{item.title},{item.director},{item.duration},{item.genre},{item.price},{item.available},{item.count}\n")

    def add_book(self, title, author, category, price, isbn, genre, num_pages):
        existing_book = next((book for book in self.books if book.title.lower() == title.lower()), None)
        if existing_book:
            existing_book.increment_count()
            print(f"Another copy of '{title}' added to the library. Total: {existing_book.count}")
        else:
            book = Book(title, author, category, price, isbn, genre, num_pages)
            self.books.append(book)
            print(f"Book '{title}' by {author} added to the library.")
        self.save_items_to_file()

    def add_magazine(self, title, author, category, price, issue_number, publication_date, editor):
        existing_magazine = next((magazine for magazine in self.magazines if magazine.title.lower() == title.lower()), None)
        if existing_magazine:
            existing_magazine.increment_count()
            print(f"Another issue of '{title}' added to the library. Total: {existing_magazine.count}")
        else:
            magazine = Magazine(title, author, category, price, issue_number, publication_date, editor)
            self.magazines.append(magazine)
            print(f"Magazine '{title}' added to the library.")
        self.save_items_to_file()

    def add_dvd(self, title, director, duration, genre, price):
        existing_dvd = next((dvd for dvd in self.dvds if dvd.title.lower() == title.lower()), None)
        if existing_dvd:
            existing_dvd.increment_count()
            print(f"Another copy of '{title}' added to the library. Total: {existing_dvd.count}")
        else:
            dvd = DVD(title, director, duration, genre, price)
            self.dvds.append(dvd)
            print(f"DVD '{title}' added to the library.")
        self.save_items_to_file()

    def display_items(self):
        if not self.books and not self.magazines and not self.dvds:
            print("No items in the library.")
        else:
            print("Books available in the library:")
            for idx, book in enumerate(self.books, 1):
                status = "Available" if book.available else "Not Available"
                print(f"{idx}. {book.title} by {book.author} - Category: {book.category} - Price: ${book.price} - ISBN: {book.isbn} - Genre: {book.genre} - Number of Pages: {book.num_pages} - {status} - Copies: {book.count}")

            print("Magazines available in the library:")
            for idx, magazine in enumerate(self.magazines, 1):
                status = "Available" if magazine.available else "Not Available"
                print(f"{idx}. {magazine.title} by {magazine.author} - Category: {magazine.category} - Price: ${magazine.price} - Issue Number: {magazine.issue_number} - Publication Date: {magazine.publication_date} - Editor: {magazine.editor} - {status} - Copies: {magazine.count}")

            print("DVDs available in the library:")
            for idx, dvd in enumerate(self.dvds, 1):
                status = "Available" if dvd.available else "Not Available"
                print(f"{idx}. {dvd.title} by {dvd.director} - Duration: {dvd.duration} - Genre: {dvd.genre} - Price: ${dvd.price} - {status} - Copies: {dvd.count}")

    def register_user(self, username, password):
        user = User(username, password)
        self.users.append(user)
        print(f"User '{username}' registered successfully.")
        self.save_users_to_file()

    def authenticate_user(self, username, password):
        for user in self.users:
            if user.username == username and user.password == password:
                return user
        return None

    def borrow_item(self, user, title, item_type):
        if item_type == "book":
            items = self.books
        elif item_type == "magazine":
            items = self.magazines
        elif item_type == "dvd":
            items = self.dvds
        else:
            print("Invalid item type.")
            return

        for item in items:
            if item.title.lower() == title.lower() and item.available:
                item.available = False
                if item_type == "book":
                    user.borrowed_books.append(item)
                elif item_type == "magazine":
                    user.borrowed_magazines.append(item)
                elif item_type == "dvd":
                    user.borrowed_dvds.append(item)
                due_date = datetime.datetime.now() + datetime.timedelta(days=14)
                print(f"You have borrowed '{item.title}' by {item.author}. Please return by {due_date.strftime('%Y-%m-%d')}.")
                return
        print(f"{item_type.capitalize()} '{title}' is either not available or does not exist in the library.")

    def return_item(self, user, title, item_type):
        if item_type == "book":
            items = user.borrowed_books
        elif item_type == "magazine":
            items = user.borrowed_magazines
        elif item_type == "dvd":
            items = user.borrowed_dvds
        else:
            print("Invalid item type.")
            return

        for item in items:
            if item.title.lower() == title.lower() and not item.available:
                item.available = True
                items.remove(item)
                print(f"Thank you for returning '{item.title}' by {item.author}.")
                return
        print(f"Either the {item_type} was not borrowed or does not exist in your borrowed items.")

    def display_users(self):
        if not self.users:
            print("No users in the system.")
        else:
            print("Users registered in the system:")
            for idx, user in enumerate(self.users, 1):
                print(f"{idx}. Username: {user.username}")

    def save_users_to_file(self):
        with open("user.txt", "w") as file:
            for user in self.users:
                file.write(f"{user.username},{user.password}\n")


def main():
    library = Library()
    while True:
        print("\nLibrary Management System")
        print("1. Add a book")
        print("2. Add a magazine")
        print("3. Add a DVD")
        print("4. Display all items")
        print("5. Register a new user")
        print("6. Borrow an item")
        print("7. Return an item")
        print("8. Display all users")
        print("9. Quit")

        choice = input("Enter your choice (1-9): ")

        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            category = input("Enter book category: ")
            price = float(input("Enter book price: "))
            isbn = input("Enter book ISBN: ")
            genre = input("Enter book genre: ")
            num_pages = int(input("Enter number of pages: "))
            library.add_book(title, author, category, price, isbn, genre, num_pages)
        elif choice == "2":
            title = input("Enter magazine title: ")
            author = input("Enter magazine author: ")
            category = input("Enter magazine category: ")
            price = float(input("Enter magazine price: "))
            issue_number = input("Enter magazine issue number: ")
            publication_date = input("Enter magazine publication date (YYYY-MM-DD): ")
            editor = input("Enter magazine editor: ")
            library.add_magazine(title, author, category, price, issue_number, publication_date, editor)
        elif choice == "3":
            title = input("Enter DVD title: ")
            director = input("Enter DVD director: ")
            duration = input("Enter DVD duration: ")
            genre = input("Enter DVD genre: ")
            price = float(input("Enter DVD price: "))
            library.add_dvd(title, director, duration, genre, price)
        elif choice == "4":
            library.display_items()
        elif choice == "5":
            username = input("Enter username: ")
            password = input("Enter password: ")
            library.register_user(username, password)
        elif choice == "6":
            username = input("Enter your username: ")
            password = input("Enter your password: ")
            user = library.authenticate_user(username, password)
            if user:
                title = input("Enter the title of the item you want to borrow: ")
                item_type = input("Enter the type of the item (book/magazine/dvd): ")
                library.borrow_item(user, title, item_type)
            else:
                print("Invalid username or password.")
        elif choice == "7":
            username = input("Enter your username: ")
            password = input("Enter your password: ")
            user = library.authenticate_user(username, password)
            if user:
                title = input("Enter the title of the item you want to return: ")
                item_type = input("Enter the type of the item (book/magazine/dvd): ")
                library.return_item(user, title, item_type)
            else:
                print("Invalid username or password.")
        elif choice == "8":
            library.display_users()
        elif choice == "9":
            print("Thank you for using the Library Management System.")
            library.save_items_to_file()
            library.save_users_to_file()
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 9.")


if __name__ == "__main__":
    main()
