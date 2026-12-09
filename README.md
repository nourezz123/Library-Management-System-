# Library Management System

**A command-line library management system in Python, built with object-oriented design: it manages books, magazines and DVDs, registers users, and handles borrowing and returns.**

![Python](https://img.shields.io/badge/python-3.x-blue)
![OOP](https://img.shields.io/badge/design-object--oriented-2c5364)

---

## Features

- **Three item types**, each with its own attributes:
  - **Book:** title, author, category, price, ISBN, genre, page count
  - **Magazine:** title, author, category, price, issue number, publication date, editor
  - **DVD:** title, director, duration, genre, price
- **Inventory counts:** adding an item that already exists increases its count instead of creating a duplicate.
- **User accounts:** register users and authenticate them with a username and password.
- **Borrowing and returns:** availability and counts update when items are borrowed and returned.
- **Saved to disk:** the catalogue is saved to `library.txt` and loaded again at start-up. Users are written to `user.txt`.

## Design

| Class | Responsibility |
|---|---|
| `Book`, `Magazine`, `DVD` | Item models with their attributes, availability and count |
| `User` | A library member's credentials and data |
| `Library` | Catalogue, users, persistence, borrowing and returns |

## Usage

```bash
python App.py
```

```
Library Management System
1. Add a book
2. Add a magazine
3. Add a DVD
4. Display all items
5. Register a new user
6. Borrow an item
7. Return an item
8. Display all users
9. Quit
```

## Author

**Nour Ezz** · [GitHub](https://github.com/nourezz123) · [LinkedIn](https://www.linkedin.com/in/nourezz)
