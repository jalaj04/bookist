from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB_PATH = "books.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("CREATE TABLE IF NOT EXISTS books (id INTEGER PRIMARY KEY AUTOINCREMENT, " \
    "title TEXT, author TEXT, price INTEGER, owned INTEGER DEFAULT 0)")
    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    conn = get_db()
    if request.method == "POST":
        title = request.form["title"]
        price = int(request.form["price"])
        author = request.form['author']
        conn.execute("INSERT INTO books (title, price, author) VALUES (?, ?, ?)", (title, price, author))
        conn.commit()
        conn.close()
        return redirect(url_for("index"))
    
    sort = request.args.get("sort", "default")
    order = {"price_asc": "ORDER BY price ASC", "price_desc": "ORDER BY price DESC", "title": "ORDER BY title COLLATE NOCASE ASC"}
    order_clause = order.get(sort, "")
    status = request.args.get("status", "all")
    q = request.args.get("q", "").strip()
    if q:
        books = conn.execute(f"SELECT * FROM books WHERE title LIKE ? or author LIKE ? {order_clause}", (f"%{q}%", f"%{q}%")).fetchall()
    elif status in ("owned", "not_owned"):
        if status == "owned":
            books = conn.execute(f"SELECT * FROM books WHERE owned = ? {order_clause}", (1,)).fetchall()
        elif status == "not_owned":
            books = conn.execute(f"SELECT * FROM books WHERE owned = ? {order_clause}", (0,)).fetchall()
        else:
            books = conn.execute("SELECT * FROM books").fetchall()
    else:
        books = conn.execute(f"SELECT * FROM books {order_clause}").fetchall()
    total_needed = sum(book["price"] for book in books if not book["owned"])

    
    
    conn.close()
    return render_template("index.html", books=books, total_needed=total_needed, status=status, q=q, sort=sort)

@app.route("/toggle/<int:book_id>", methods=["POST"])
def update(book_id):
    conn = get_db()
    conn.execute("UPDATE books SET owned = 1 - owned WHERE id = ?", (book_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

@app.route("/delete/<int:book_id>", methods=["POST"])
def delete(book_id):
    conn = get_db()
    conn.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))


@app.route("/edit/<int:book_id>", methods=["POST", "GET"])
def edit(book_id):
    conn = get_db()
    if request.method == "POST":
        title=request.form["title"]
        author=request.form["author"]
        price=int(request.form["price"])
        conn.execute("UPDATE books SET title = ?, author = ?, price = ? WHERE id = ?", (title, author, price, book_id))
        conn.commit()
        conn.close()
        return redirect(url_for("index"))
    book = conn.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
    conn.close()
    return render_template("edit.html", book=book)


if __name__ == "__main__":
    app.run(debug=True, port=5001)