# Ételbevitel sqlite-ba


import sqlite3
import os

conn=sqlite3.connect("Étlap a pénztárhoz.db")
cursor=conn.cursor()

db_path=os.path.abspath("Étlap a pénztárhoz.db")
print("Itt keresd:", db_path)


#Milyen táblákra lesz szükségünk?
#   Asztal: id, szám
#   Kaja Menü: id, Kaja neve, Ára
#   Ital Menü: id, Ital neve, Ára
#   Rendelés: id, szám(???), asztal_id, kaja_id, ital_id, készítés állapota
#   #

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Asztal(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               Asztal_száma INTEGER NOT NULL
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Étel_menü(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        neve TEXT NOT NULL,
        ára INTEGER NOT NULL
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Ital_menü(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        neve TEXT NOT NULL,
        ára INTEGER NOT NULL
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Rendelés (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        asztal_id INTEGER NOT NULL,
        étel_id INTEGER NOT NULL,
        ital_id INTEGER NOT NULL,
        FOREIGN KEY (asztal_id) REFERENCES Asztal (id),
        FOREIGN KEY (étel_id) REFERENCES Étel_menü (id),
        FOREIGN KEY (ital_id) REFERENCES Ital_menü (id)
    )
''')

conn.commit()

# Étel szótár az áraknak
étel_árak= {
    "Melegszendvics":8,
    "Hamburger":10,
    "Hotdog":8,
    "Pizza":15,
    "Csirkebox":20,
    "Csülök":30,
    "Sültcsirkecomb":20,
    "Köret":7
}

for x, y in étel_árak.items():
    print ("név",x, "ár", y)
    cursor.executemany('''
        INSERT INTO Étel_menü (neve, ára)
        VALUES (?, ?)''', (x,y))

# Ital szótár az áraknak
ital_árak={
   "Sprite":5,
   "Heineken":8,
   "Tuborg":6,
   "Coronita":4,
   "Vörösbor":5,
   "Fehérbor":5,
   "Víz":4,
   "Cola":5,
   "Fanta":4,
   "Tömény":8
}

for x,y in ital_árak:
    cursor.execute('''
        INSERT INTO Ital_menü (neve, ára)
        VALUES (x,y)''')
    
conn.commit()

cursor.execute('''
    SELECT Étel_menü.id, Étel_menü.neve, Étel_menü.ára
    FROM Étel_menü
    ORDER by Étel_menü.id''')

kaják=cursor.fetchall()

for row in kaják:
    print(f"{id}, {neve}, {ára}")