
from flask import Flask, jsonify, request

app = Flask(__name__)

books = [
    {"id": 1, "title": "Python Programming", "author": "John"},
    {"id": 2, "title": "Java Programming", "author": "Smith"},
    {"id": 3, "title": "Web Development", "author": "David"}
]

@app.route("/")
def home():
    return jsonify({
        "message": "Library Management System API",
        "status": "Running Successfully"
    })

@app.route("/books", methods=["GET"])
def get_books():
    return jsonify({
        "total_books": len(books),
        "books": books
    })

@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return jsonify(book)
    return jsonify({"error": "Book not found"}), 404

@app.route("/books", methods=["POST"])
def add_book():
    data = request.get_json()

    if not data or "title" not in data or "author" not in data:
        return jsonify({"error": "Title and author are required"}), 400

    new_book = {
        "id": max([book["id"] for book in books], default=0) + 1,
        "title": data["title"],
        "author": data["author"]
    }

    books.append(new_book)
    return jsonify(new_book), 201

@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    data = request.get_json()

    for book in books:
        if book["id"] == book_id:
            if "title" in data:
                book["title"] = data["title"]
            if "author" in data:
                book["author"] = data["author"]
            return jsonify(book)

    return jsonify({"error": "Book not found"}), 404

@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return jsonify({"message": "Book deleted successfully"})

    return jsonify({"error": "Book not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
