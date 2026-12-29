Library Management System

1. Introduction

The Library Management System is a full-stack web application developed to manage library activities digitally. It allows users to register, log in, and manage book records through a REST API.

2. Objectives

- Develop a user login and registration system.
- Store user information securely.
- Manage book records.
- Add new books.
- View available books.
- Update book details.
- Delete book records.
- Integrate a database with the application.

3. Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- SQLite
- REST API

4. Main Features

1. User Registration
2. User Login
3. Add Books
4. View Books
5. Search Books
6. Update Books
7. Delete Books
8. Database Integration

5. Database

SQLite is used to store user information and book records.

Two main tables are used:

- Users Table
- Books Table

Passwords are stored using password hashing.

6. REST API

The application provides the following endpoints:

Method| Endpoint| Description
GET| /books| View all books
GET| /books/<id>| View one book
POST| /books| Add a new book
PUT| /books/<id>| Update a book
DELETE| /books/<id>| Delete a book
POST| /register| Register a user
POST| /login| Login a user

7. Conclusion

The Library Management System provides an organized way to manage library activities. It reduces manual work and helps users manage book records efficiently through a full-stack web application.
