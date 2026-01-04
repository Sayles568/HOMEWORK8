import sqlite3

connection = sqlite3.connect("base.sl3", 5)
cur = connection.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS Fruits (ID INTEGER PRIMARY KEY AUTOINCREMENT,Назва_фрукта TEXT,Колір TEXT);""")

cur.execute("INSERT INTO Fruits (Назва_фрукта, Колір) VALUES ('Яблуко', 'Червоне');")
cur.execute("INSERT INTO Fruits (Назва_фрукта, Колір) VALUES ('Банан', 'Жовтий');")
cur.execute("INSERT INTO Fruits (Назва_фрукта, Колір) VALUES ('Апельсин', 'Помаранчевий');")

cur.execute("UPDATE Fruits SET Колір='Зелене' WHERE Назва_фрукта='Яблуко';")

cur.execute("SELECT * FROM Fruits WHERE Колір='Жовтий';")
print("Жовті фрукти:", cur.fetchall())

cur.execute("SELECT * FROM Fruits;")
print("Усі фрукти:", cur.fetchall())

connection.commit()
connection.close()
