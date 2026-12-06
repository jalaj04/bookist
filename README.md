# My Booklister

A minimalist, warm-paper themed app which you can use to keep track of your book wishlist. 

## Description (in my words)
Booklister is an that I made because I myself faced the problem of setting up a wishlist. I would constantly lose track of books that I wanted to buy, or leave them sitting in an online cart for so long that I would completely forgot them by the time I actually had money and it was the time to buy books. Booklister fixes that by keeping everything in one place. I made it to use myself and anyone else can download and run it too. 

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

Then open `http://127.0.0.1/5000` on your browser.