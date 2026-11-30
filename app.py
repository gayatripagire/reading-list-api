import json
from flask import Flask,jsonify,request,render_template

app = Flask(__name__)


def load_books():
    try:
        with open("books.json", "r") as file:
            books = json.load(file)
            return books

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Warning: books.json is empty or corrupted.")
        return []


def save_books(books):
    with open("books.json", "w") as file:
        json.dump(books, file, indent=4)

books = load_books()

@app.route("/hello")
def hello():
    return "Hello! Welcome to my Reading List API."

@app.route("/")
def home():
    return render_template("index.html")



@app.route("/books", methods=["GET"])
def get_books():
    status = request.args.get("status")

    if status:
        if status not in ["to-read", "reading", "finished"]:
            return jsonify({"error": "invalid status"}), 400

        filtered_books = [
            book for book in books
            if book["status"] == status
        ]

        return jsonify(filtered_books), 200

    return jsonify(books), 200

    

@app.route("/books", methods=["POST"])
def add_book():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON object is required"}), 400

    title = data.get("title")
    author = data.get("author")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "title is required"}), 400

    if not isinstance(author, str) or not author.strip():
        return jsonify({"error": "author is required"}), 400

    status = data.get("status", "to-read")

    if status not in ["to-read", "reading", "finished"]:
        return jsonify({"error": "invalid status"}), 400

    if books:
        new_id = max(book["id"] for book in books) + 1
    else:
        new_id = 1

    new_book = {
        "id": new_id,
        "title": title.strip(),
        "author": author.strip(),
        "status": status
    }

    books.append(new_book)
    save_books(books)

    return jsonify(new_book), 201


@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return jsonify(book), 200

    return jsonify({"error": "Book not found"}), 404


@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data:
        return jsonify({"error": "JSON object is required"}), 400

    for book in books:
        if book["id"] == book_id:

            if "title" in data:
                if not isinstance(data["title"], str) or not data["title"].strip():
                    return jsonify({"error": "title is required"}), 400
                book["title"] = data["title"].strip()

            if "author" in data:
                if not isinstance(data["author"], str) or not data["author"].strip():
                    return jsonify({"error": "author is required"}), 400
                book["author"] = data["author"].strip()

            if "status" in data:
                if data["status"] not in ["to-read", "reading", "finished"]:
                    return jsonify({"error": "invalid status"}), 400
                book["status"] = data["status"]

            save_books(books)
            return jsonify(book), 200

    return jsonify({"error": "Book not found"}), 404


@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            save_books(books)
            return "", 204

    return jsonify({"error": "Book not found"}), 404



if __name__ == "__main__":
    app.run(debug=True)
