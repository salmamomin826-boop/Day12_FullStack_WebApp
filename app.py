from flask import Flask, jsonify, request
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3

app = Flask(__name__)

DATABASE = "library.db"


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return jsonify({
        "message": "Library Management System",
        "status": "Running Successfully"
    })


# USER REGISTRATION
@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    if not data or not all(
        key in data for key in ["name", "email", "password"]
    ):
        return jsonify({"message": "All fields are required"}), 400

    conn = get_connection()

    try:
        hashed_password = generate_password_hash(data["password"])

        conn.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (data["name"], data["email"], hashed_password)
        )

        conn.commit()
        return jsonify({"message": "Registration successful"}), 201

    except sqlite3.IntegrityError:
        return jsonify({"message": "Email already registered"}), 409

    finally:
        conn.close()


# USER LOGIN
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data or not all(
        key in data for key in ["email", "password"]
    ):
        return jsonify({"message": "Email and password required"}), 400

    conn = get_connection()

    user = conn.execute(
        "SELECT * FROM users WHERE email = ?",
        (data["email"],)
    ).fetchone()

    conn.close()

    if user and check_password_hash(user["password"], data["password"]):
        return jsonify({"message": "Login successful"})

    return jsonify({"message": "Invalid email or password"}), 401


# GET ALL BOOKS
@app.route("/books", methods=["GET"])
def get_books():
    conn = get_connection()
    books = conn.execute("SELECT * FROM books").fetchall()
    conn.close()

    return jsonify([dict(book) for book in books])


# ADD BOOK
@app.route("/books", methods=["POST"])
def add_book():
    data = request.get_json()

    if not data or not all(
        key in data for key in ["title", "author"]
    ):
        return jsonify({"error": "Title and author required"}), 400

    conn = get_connection()

    cursor = conn.execute(
        "INSERT INTO books (title, author) VALUES (?, ?)",
        (data["title"], data["author"])
    )

    conn.commit()
    book_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "message": "Book added successfully",
        "id": book_id
    }), 201


# GET SINGLE BOOK
@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    conn = get_connection()

    book = conn.execute(
        "SELECT * FROM books WHERE id = ?", (book_id,)
    ).fetchone()

    conn.close()

    if book:
        return jsonify(dict(book))

    return jsonify({"error": "Book not found"}), 404


# UPDATE BOOK
@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    data = request.get_json()

    if not data or not all(
        key in data for key in ["title", "author"]
    ):
        return jsonify({"error": "Title and author required"}), 400

    conn = get_connection()

    cursor = conn.execute(
        "UPDATE books SET title = ?, author = ? WHERE id = ?",
        (data["title"], data["author"], book_id)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Book not found"}), 404

    return jsonify({"message": "Book updated successfully"})


# DELETE BOOK
@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    conn = get_connection()

    cursor = conn.execute(
        "DELETE FROM books WHERE id = ?", (book_id,)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Book not found"}), 404

    return jsonify({"message": "Book deleted successfully"})


if __name__ == "__main__":
    create_tables()
    app.run(debug=True)
