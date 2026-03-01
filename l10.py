import sqlite3

connection = sqlite3.connect("itstep-DB.s13", 5)

cur = connection.cursor()

# print(connection)
# print(cur)


# cur.execute("CREATE TABLE students (name TEXT);")
# connection.commit()

# cur.execute("INSERT INTO students (name) VALUES ('Nick');")
# connection.commit()

# cur.execute("DELETE FROM first_table WHERE rowid-4")
# connection.commit()

cur.execute("SELECT rowid, name FROM students;")
connection.commit()

res = cur.fetchall()
print(res)
