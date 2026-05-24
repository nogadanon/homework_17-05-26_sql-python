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
# wrong!!- print(run_query_select('SELECT title FROM books WHERE title IS NOT NULL'))
books = run_query_select(f'SELECT * FROM books')
for row in books:
    print(row['title'])

print()
# Add a WHERE clause to show only books published after 1960.
# wrong!!- print(run_query_select('SELECT title, year FROM books WHERE title IS NOT NULL AND year > 1960'))
for row in books:
    if row['year'] > 1960:
        print(row['title'])

print()
# 6. Write an INNER JOIN to print: title — author name (e.g. 1984 — George Orwell).
# wrong!!- print(run_query_select('SELECT b.title, a.name AS author FROM books b JOIN authors a ON b.author_id = a.id'))
rows = run_query_select('SELECT b.title, a.name FROM books b JOIN authors a ON b.author_id = a.id')
for row in rows:
    print(f'{row['title']} - {row['name']}')

print()
# 7. Add input() to let the user add a new book. Wrap the INSERT in try/except.
book = str(input('enter book title: '))
author = int(input('enter author id number: '))
year = int(input('enter publication year: '))

try:
    run_update_query(f"INSERT INTO books (title, author_id, year) VALUES (?, ?, ?)", (book, author, year))
except Exception as e:
    print('failed to insert', e)

B = run_query_select(f'SELECT * FROM books')
pprint(B)



