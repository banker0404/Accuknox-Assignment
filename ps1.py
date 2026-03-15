import requests
import sqlite3

url = "https://openlibrary.org/search.json?q=python"

response = requests.get(url)
data = response.json()

books = data['docs'][:100] #get 100 books

conn = sqlite3.connect('books.db')
cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS books( title TEXT, 
               author_name TEXT, first_publish_year INTEGER)''')

for book in books:
    title = book.get('title', 'unknown')
    author_name = book.get('author_name', ['unknown'])[0]
    year = book.get('first_publish_year', None)

    cursor.execute('INSERT INTO books VALUES (?, ?, ?)', (title, author_name, year))

conn.commit()

for row in cursor.execute('SELECT * FROM books'):
    print(row)

conn.close()