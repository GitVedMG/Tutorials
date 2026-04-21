import sqlite3 

connection = sqlite3.connect("crud.db")
cursor = connection.cursor()


# print ('''hello
# kushagra 
# mishra''')
cursor.execute(''' 
CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, age INTEGER)
''')
connection.commit()

#insert 
# name = "kushagra "
# age  = 30
# data = (
#     ("name 1", 1),
#     ("name 2", 2),
#     ("name 3", 3),
#     ("name 4", 4),
#     ("name 5", 5),
#     ("name 6", 6),
#     ("name 7", 7),
#     ("name 8", 8)
# )
# cursor.executemany(''' INSERT INTO students (name, age) VALUES (?,?) ''', data)
# connection.commit()

# display data

cursor.execute(''' SELECT * FROM students ''')
rows = cursor.fetchall()
for row in rows:
    print(row)

# update data
cursor.execute(''' UPDATE students SET age = ?  WHERE id = ? ''', (100, 5))
connection.commit()
print ("\n after update")
cursor.execute(''' SELECT * FROM students ''')
rows = cursor.fetchall()
for row in rows:
    print(row)


print("\n after deletion")
# delet data
cursor.execute(''' DELETE FROM students WHERE id = ? ''', (5,))
connection.commit()

cursor.execute(''' SELECT * FROM students ''')
rows = cursor.fetchall()
for row in rows:
    print(row)


