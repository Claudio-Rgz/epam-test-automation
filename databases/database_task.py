import sqlite3

connection = sqlite3.connect("films_db.db")
cursor = connection.cursor()

cursor.execute("create table films (id integer, title text, director text, release_year integer)")

films_list = [
    (1, "Inception", "Christopher Nolan", 2010),
    (2, "The Matrix", "Wachowski Brothers", 1999),
    (3, "Django Unchained", "Quentin Tarantino", 2011),
]

# insert the data in films_list list
cursor.executemany("insert into films values (?,?,?,?)", films_list)

# print the sql data stored in films_db
for row in cursor.execute("select * from films"):
    print(row)

# update the data in films_db
cursor.execute("update films set release_year = 2012 where id = 3")

# print the empty films_db
print("Updated database")
for row in cursor.execute("select * from films"):
    print(row)

# delete the data in films_db
cursor.execute("delete from films")

# print the empty films_db
print("Empty database")
for row in cursor.execute("select * from films"):
    print(row)

connection.close()