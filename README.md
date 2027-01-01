# Python Assessment 1

- `books.py`: fetches books from Open Library, saves them in SQLite and displays them
- `scores.py`: fetches scores from a local mock API and draws a bar chart
- `import_users.py`: imports users from a CSV file into SQLite

## How to run
    pip install requests matplotlib
    python books.py
    python import_users.py

For the chart, start `python -m http.server 8000` in one terminal, then run `python scores.py` in another.