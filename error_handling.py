# try : 
#     inp = int(input("enter your age : "))
#     print(inp)
# except Exception as e :
#     print (e)

# for i in range (5):
#         print ("very important")
# finally :
#     print("this will execute no matter the previous output")
# else :
#     for i in range (5):
#         print ("very important")

# inp = int(input("enter your age : "))
# print(inp)

# # print ("something went wrong with input")
# for i in range (5):
#     print ("very important")



# #raise
# inp = int(input("enter your age : "))
# if inp <= 0 :
#     raise ValueError("age cannot be smaller then 1")
# print (inp)

# try 
# except 
# Exception
# else
# raise 
# finally


# try :
#     inp = int(input("enter your age : "))
#     if inp <= 0 :
#         raise ValueError("you cannot enter age which is 0 or smaller then 0 ")
# except Exception as e:
#     print(e)
# else : 
#     print ("i am else block")
# finally :
#     print ("i will get exceuted as any cost")


import sqlite3

# 1. Connect to database (creates it if it doesn't exist)
connection = sqlite3.connect("my_database.db")
cursor = connection.cursor()

# 2. CREATE Table
cursor.execute('''CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, age INTEGER)''')

data = ('kushagra kumar', 20), ('god mishra', 22)
# 3. INSERT (Create) data
cursor.executemany('''INSERT INTO students (name, age) VALUES (?,?)''', data)
connection.commit() # Save changes

# 4. SELECT (Read) data
print("--- All Students ---")
cursor.execute('''SELECT * FROM students''')
rows = cursor.fetchall()
for row in rows:
    print(row)

idd = 6
name = 'kushagra god'
# 5. UPDATE data
cursor.execute('''UPDATE students SET name = ? WHERE id = ?''', (name, idd))
connection.commit()

print("--- before deletion ---")
cursor.execute('''SELECT * FROM students''')
rows = cursor.fetchall()
for row in rows:
    print(row)

# 6. DELETE data
cursor.execute('''DELETE FROM students WHERE id = ?''', (idd,))
connection.commit()

# Fetch again to see changes
print("\n--- After Update and Delete ---")
cursor.execute("SELECT * FROM students")
print(cursor.fetchall())

# 7. Close connection
connection.close()