import requests
import sqlite3 
url = "http://localhost:7000/user/data"

responce = requests.get(url)
connection = sqlite3.connect("crud.db")
cursor = connection.cursor()
cursor.execute(''' 
CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, age INTEGER)
''')
connection.commit()

if responce.status_code == 200:
    data = responce.json()
    
    # The API returns a single dictionary. Iterating over it would give keys, not rows.
    # We check if it's a list or a single dictionary to be safe.
    if isinstance(data, list):
        for row in data:
            cursor.execute(''' INSERT INTO students (name, age) VALUES (?,?) ''', (row['name'], row['age']))
    else:
        # Assuming data is a single dictionary: {'name': '...', 'age': ...}
        cursor.execute(''' INSERT INTO students (name, age) VALUES (?,?) ''', (data['name'], data['age']))
    
    connection.commit()
    print("Data successfully stored in crud.db")
else:
    print(f"Failed to fetch data. Status code: {responce.status_code}")

