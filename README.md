# My Booklister

A minimalist, warm-paper themed app which you can use to keep track of your book wishlist.

**Live Demo:** [Click Me](https://jalaj.pythonanywhere.com)

## Features
- Add book titles, authors, and prices (₹).
- Edit any entry simply and comfortably.
- Set a book's status (owned or not owned) and filter your list by status.
- View the total budget needed for unowned books right at the top of the home page.

## Screenshots

![Home View](images/home.png)
![Edit View](images/edit.png)

## Tech Stack
- **Backend:** Python, Flask, SQLite
- **Frontend:** HTML, CSS

## Run locally

```bash
git clone https://github.com/jalaj04/bookist.git
cd bookist
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open [http://127.0.0.1/5000](http://127.0.0.1/5000) on your browser.