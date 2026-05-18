#Library Management API

This project is a Library Management API developed using FastAPI. It allows users to manage books in a digital library system by adding, searching, borrowing, and returning books.

---

#Features

- Add new books to the library
- Search books by title, author, or genre
- View all books
- View available books only
- Borrow books using ID or title
- Return borrowed books
- View overdue books (demo)

---

Technologies Used

- Python
- FastAPI
- Uvicorn
- Pydantic

---

How to Run the Project

1. Install dependencies:
   pip install fastapi uvicorn

2. Run the API:
   python -m uvicorn main:app --reload

3. Open in browser:
   http://127.0.0.1:8000/docs

---

API Endpoints

| Method | Endpoint      | Description                      |
|--------|-------------|----------------------------------|
| GET    | /           | Show available books            |
| GET    | /books      | Get all books / search          |
| GET    | /available  | Get available books             |
| POST   | /books      | Add a new book                  |
| POST   | /borrow     | Borrow a book                   |
| POST   | /return     | Return a book                   |
| GET    | /overdue    | View overdue books              |

---

Data Structure

Each book contains:

- id (integer)
- title (string)
- author (string)
- genre (string)
- available (boolean)

---

Limitations

- Uses in-memory storage (data resets when server stops)
- No authentication system
- Not connected to a real database

---

Summary

This project demonstrates how APIs can be used to automate library operations and improve efficiency in managing resources.