# Ételbevitel sqlite-ba
# 
# CÉL: Összerakni a táblákat és megcsinálni a viszonyokat közte, 
# hogy majd egy - egy metódussal rendeléseket lehessen felvenni a különböző asztalokhoz.#
# 
# #


import sqlite3
import os
import random

db_path="C:\\Users\\A57567207\\OneDrive - Deutsche Telekom AG\\Desktop\\Munka\\Python\\Demok\\Menübevitel\\Étlap a pénztárhoz.db"
conn=sqlite3.connect(db_path)
cursor=conn.cursor()




#        ___________________________________________________________________________________________________________________________
#       |                                                                                                                           |
#       |   Sqlite környezet kialakítása: Asztal tábla, Itallap tábla, Étellap tábla, Rendelés tábla ahová mindent merge-lek majd.  |  
#       |___________________________________________________________________________________________________________________________|
# 

#   Milyen táblákra lesz szükségünk?
#   Asztal: id, szám
#   Kaja Menü: id, Kaja neve, Ára
#   Ital Menü: id, Ital neve, Ára
#   Rendelés: id, szám(???), asztal_id, kaja_id, ital_id, készítés állapota
#   #

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Asztal(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               Asztal_száma INTEGER NOT NULL UNIQUE,
               Vendégszám INTEGER NOT NULL
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Étel_menü(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        neve TEXT NOT NULL UNIQUE,
        ára INTEGER NOT NULL
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Ital_menü(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        neve TEXT NOT NULL UNIQUE,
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
#
#        _______________________________________________________________________________________________
#       |                                                                                               |
#       |   Ételek italok felvitele a sqlite-ba dictből (valszeg átalakítom majd xls-ből behúzásra).    | 
#       |_______________________________________________________________________________________________|
# 
# 
#########################################
#   Étel_adatbázis feltöltése dict-ből  #
#########################################

# Étel szótár az áraknak
def étel_adatbázis():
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
        #print ("név",x, "ár", y)
        cursor.execute('''
            INSERT OR IGNORE INTO Étel_menü (neve, ára)
            VALUES (?, ?)''', (x,y))
    
    conn.commit()

##########################################
#   Ital_adatbázis feltöltése dict-ből   # 
##########################################

def ital_adatbázis():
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

    for x, y in ital_árak.items():
        print (x,y)
        cursor.execute('''
            INSERT OR IGNORE INTO Ital_menü (neve, ára)
            VALUES (?,?)''', (x,y))
    
    conn.commit()


def Ételmenü_all():
    cursor.execute('''
        SELECT Étel_menü.id, Étel_menü.neve, Étel_menü.ára
        FROM Étel_menü
        ORDER by Étel_menü.id''')

    kaják=cursor.fetchall()
    return kaják



def Italmenü_all():
    cursor.execute('''
        SELECT Ital_menü.id, Ital_menü.neve, Ital_menü.ára
        FROM Ital_menü
        ORDER by Ital_menü.id''')

    italok=cursor.fetchall()
    return italok


def Menükiiratás():
    print(f"Melyik menüt szeretnéd megnézni (kérjük add meg a számát)")
    print(" 1. Étlap", "2. Itallap", sep=" \n ")
    
    lst=[Ételmenü_all(), Italmenü_all()]
    
    try:
        szám=int(input())-1
        for row in lst[szám]:
            print(row)
            id, neve, ára=row    
            print(id, neve, ára)
    except (ValueError, IndexError):
        print("Mivel nem tudtad jól megadni a választ, ezért kiírom neked az összeset")
        for x in range(2):
            for row in lst[x]:
                #print (row)
                id, neve, ára=row    
                print(id, neve, ára)



#
# 
# ############################### 
#   Asztal Class megkreálása    #
# ###############################
# 

class Asztalszámgeneráló:
    def __init__(self):
        self.lst_szabad=[1,2,3,4,5,6,7,8,9,10]
        self.lst_foglalt=[]
        

    def asztalszám_generáló(self):        
        try:
            szám=self.lst_szabad.pop(0)
            self.lst_foglalt.append(szám)        
            return szám
        except IndexError:
            return 0

class Asztal:
    def __init__(self, vendégszám, generátor):
        self.vendégszám=vendégszám
        self.szám=generátor.asztalszám_generáló()
        print(self.szám)       
        print("Vendégszám:", vendégszám,"asztalszám:", self.szám)
        if self.szám==0:
            print(f"Sajnos teltházunk, van nem tudjuk önöket fogadni")
        else:
            cursor.execute('''
            INSERT INTO Asztal (Vendégszám, Asztal_száma) VALUES (?, ?)''', (vendégszám, self.szám))
            conn.commit()
            cursor.execute('''
            SELECT id , Vendégszám, Asztal_száma FROM Asztal ORDER BY id DESC''')
            asztal_adatok=cursor.fetchone()
            id1, vendég, asztal =asztal_adatok 

            print(f"Adatok:", "id:", {id1}, "Vendésgszám:", {vendég}, "Asztalszám:", {asztal})

    


#asztal1=Asztal(2)

def Asztaltörlés(asztalszám):

    cursor.execute('''
        DELETE FROM Asztal  
        WHERE Asztal_száma = ?
    ''', (asztalszám,))
    print (f"Töröltem a {asztalszám} számú asztalt")
    conn.commit()

def Asztal_adatbázis():
    cursor.execute('''
    SELECT Asztal.id, Asztal.Asztal_száma, Asztal.Vendégszám
    FROM Asztal
    ORDER by id''')
    asztalok=cursor.fetchall()
    if len(asztalok)<1:
        print(f"Nincs foglalt asztalunk")
    else:
        for row in (asztalok):
            #print
            id, Száma, Vendégszám=row
            print(f"Id:{id} Asztalszám: {Száma} Vendégszám: {Vendégszám}")
            return Száma

#
# 
# ###########################################################
#   Random asztal generáló az asztal class tesztelésére.    #
# ###########################################################
# #

def asztalclass_test():
    lst_test=[1,2,3,4,5,6,7,8,9,10]
    random.shuffle(lst_test)
    print (lst_test)
    generátor=Asztalszámgeneráló()
    for x in lst_test:
        print(x)
        Asztal(x, generátor)
        #del lst_test[x]
    print ("készen vannak az asztalok")


def asztaltörlés_full():
    cursor.execute('''
        DELETE FROM Asztal''')
    conn.commit()
    print ("Asztalok törölve!")




#asztaltörlés_full()

Asztaltörlés(7)

asztalclass_test()


Asztal_adatbázis()




#
# 
#   NEXT TASK: Asztal Class rendberakása    #


# #
# #
#Menükiiratás()