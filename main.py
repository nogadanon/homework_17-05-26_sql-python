from db import run_query_select, run_update_query

run_update_query("""DROP TABLE IF EXISTS authors;""")
run_update_query("""DROP TABLE IF EXISTS books;""")

# Create main.py. Run the two CREATE TABLE statements using run_update_query()..
run_update_query('''CREATE TABLE authors (
  id      INTEGER PRIMARY KEY,
  name    TEXT    NOT NULL,
  country TEXT
);''')

run_update_query('''CREATE TABLE books (
  id        INTEGER PRIMARY KEY,
  title     TEXT    NOT NULL,
  author_id INTEGER,
  year      INTEGER NOT NULL,
  FOREIGN KEY (author_id) REFERENCES authors(id)
);''')

#Insert all rows using run_update_query() with ? parameters — no f-strings.
run_update_query('INSERT INTO authors VALUES (?, ?, ?)', (1, 'George Orwell', 'UK'))
run_update_query('INSERT INTO authors VALUES (?, ?, ?)', (2, 'Gabriel García Márquez', 'Colombia'))
run_update_query('INSERT INTO authors VALUES (?, ?, ?)', (3, 'Haruki Murakami', 'Japan'))

run_update_query('INSERT INTO books VALUES (?, ?, ?, ?)', (1, '1984', 1, 1949))
run_update_query('INSERT INTO books VALUES (?, ?, ?, ?)', (2, 'Animal Farm', 1, 1945))
run_update_query('INSERT INTO books VALUES (?, ?, ?, ?)', (3, 'One Hundred Years of Solitude', 2, 1967))
run_update_query('INSERT INTO books VALUES (?, ?, ?, ?)', (4, 'Norwegian Wood', 3, 1987))

# Run SELECT * FROM books and print each book's title using row["title"].
print(run_query_select('SELECT title FROM books WHERE title IS NOT NULL'))

# Add a WHERE clause to show only books published after 1960.
print(run_query_select('SELECT title, year FROM books WHERE title IS NOT NULL AND year > 1960'))

# Write an INNER JOIN to print: title — author name (e.g. 1984 — George Orwell).
print(run_query_select('SELECT b.title, a.name AS author FROM books b JOIN authors a ON b.author_id = a.id'))

# Add input() to let the user add a new book. Wrap the INSERT in try/except.
book = str(input('enter book title: '))
author = str(input('enter author id number: '))
year = str(input('enter publication year: '))

try:
    run_update_query(f"INSERT INTO books (title, author_id, year)", (book, author, year))
except Exception as e:
    print('failed to insert', e)

# Missing primary key


