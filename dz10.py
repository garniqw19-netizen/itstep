import sqlite3

connection = sqlite3.connect('AnimalKingdom.sl3', 5)
cur = connection.cursor()

cur.execute("CREATE TABLE Animals (name TEXT, animal_type TEXT)")
connection.commit()

cur.execute("INSERT INTO Animals VALUES ('Лев', 'Ссавець')")
cur.execute("INSERT INTO Animals VALUES ('Крокодил', 'Плазун')")
cur.execute("INSERT INTO Animals VALUES ('Орел', 'Птах')")
cur.execute("INSERT INTO Animals VALUES ('Морська черепаха', 'Плазун')")
cur.execute("INSERT INTO Animals VALUES ('Мавпа', 'Ссавець')")
connection.commit()

cur.execute("UPDATE Animals SET name = 'Сокіл' WHERE name = 'Орел'")
connection.commit()

cur.execute("SELECT rowid, name, animal_type FROM Animals WHERE animal_type = 'Ссавець'")
print("Ссавці:", cur.fetchall())

cur.execute("SELECT rowid, name, animal_type FROM Animals")
print("Всі звірі:", cur.fetchall())

connection.close()
