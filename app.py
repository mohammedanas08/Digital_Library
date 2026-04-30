from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)
DATA_FILE = "library_data.json"

# --- HELPER FUNCTIONS ---
def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, 'r') as f:
            content = f.read().strip()
            return json.loads(content) if content else []
    except Exception:
        return []

def save_data(books):
    with open(DATA_FILE, 'w') as f:
        json.dump(books, f, indent=4)

# --- ROUTES ---
@app.route('/')
def index():
    books = load_data()
    return render_template('index.html', books=books)

@app.route('/add', methods=['POST'])
def add():
    books = load_data()
    new_book = {
        "isbn": request.form.get('isbn'),
        "title": request.form.get('title'),
        "author": request.form.get('author'),
        "is_issued": False
    }
    books.append(new_book)
    save_data(books)
    return redirect(url_for('index'))

@app.route('/toggle/<isbn>')
def toggle(isbn):
    books = load_data()
    for b in books:
        if b['isbn'] == isbn:
            b['is_issued'] = not b['is_issued']
    save_data(books)
    return redirect(url_for('index'))

@app.route('/delete/<isbn>')
def delete(isbn):
    books = load_data()
    # Logic: Keep everything EXCEPT the book with this ISBN
    books = [b for b in books if b['isbn'] != isbn]
    save_data(books)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)