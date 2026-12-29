from flask import Flask, request, jsonify
import sqlite3

app = Flask(name)

def connect_db():
return sqlite3.connect("library.db")

@app.route("/")
def home():
return "Library Management System is Running!"

@app.route("/register", methods=["POST"])
def register():
data = request.json
conn = connect_db()
conn.execute(
"CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
)
conn.execute(
"INSERT INTO users (username, password) VALUES (?, ?)",
(data["username"], data["password"])
)
conn.commit()
conn.close()
return jsonify({"message": "Registration successful"})

@app.route("/login", methods=["POST"])
def login():
data = request.json
conn = connect_db()
conn.execute(
"CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
)
user = conn.execute(
"SELECT * FROM users WHERE username=? AND password=?",
(data["username"], data["password"])
).fetchone()
conn.close()
if user:
return jsonify({"message": "Login successful"})
return jsonify({"message": "Invalid login"}), 401

@app.route("/books", methods=["GET"])
def get_books():
conn = connect_db()
conn.execute(
"CREATE TABLE IF NOT EXISTS books (id INTEGER PRIMARY KEY, title TEXT, author TEXT)"
)
books = conn.execute("SELECT * FROM books").fetchall()
conn.close()
return jsonify(books)

@app.route("/books", methods=["POST"])
def add_book():
data = request.json
conn = connect_db()
conn.execute(
"CREATE TABLE IF NOT EXISTS books (id INTEGER PRIMARY KEY, title TEXT, author TEXT)"
)
conn.execute(
"INSERT INTO books (title, author) VALUES (?, ?)",
(data["title"], data["author"])
)
conn.commit()
conn.close()
return jsonify({"message": "Book added successfully"})

@app.route("/books/"int:id" (int:id)", methods=["PUT"])
def update_book(id):
data = request.json
conn = connect_db()
conn.execute(
"UPDATE books SET title=?, author=? WHERE id=?",
(data["title"], data["author"], id)
)
conn.commit()
conn.close()
return jsonify({"message": "Book updated"})

@app.route("/books/"int:id" (int:id)", methods=["DELETE"])
def delete_book(id):
conn = connect_db()
conn.execute("DELETE FROM books WHERE id=?", (id,))
conn.commit()
conn.close()
return jsonify({"message": "Book deleted"})

if name == "main":
app.run(debug=True)
