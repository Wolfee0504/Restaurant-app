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
               Asztalszám INTEGER NOT NULL UNIQUE,
               Vendégszám INTEGER NOT NULL
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Menü(
        id INTEGER PRIMARY KEY UNIQUE,
        neve TEXT NOT NULL UNIQUE,
        ára INTEGER NOT NULL
    )
''')



cursor.execute('''
    CREATE TABLE IF NOT EXISTS Rendelés (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        asztal_szám INTEGER NOT NULL,
        menü_id INTEGER NOT NULL,
        mennyiség INTEGER NOT NULL,                    
        FOREIGN KEY (asztal_szám) REFERENCES Asztal (Asztalszám),
        FOREIGN KEY (menü_id) REFERENCES Menü (id)        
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

def ételek_id():
    cursor.execute('''
                    SELECT id
                    FROM Menü
                    WHERE id >= 101 AND id <200
                    ORDER BY id DESC''')
    utolso_id=cursor.fetchone()
    if utolso_id:
        return utolso_id[0]
    else: return None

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
        if ételek_id()==None:
            id=101
        else: id=ételek_id()+1
        print(f"az új id: {id}")
        cursor.execute('''
            INSERT OR IGNORE INTO Menü (id, neve, ára)
            VALUES (?, ?, ?)''', (id,x,y))
    
    conn.commit()

##########################################
#   Ital_adatbázis feltöltése dict-ből   # 
##########################################

def italok_id():
    cursor.execute('''
                    SELECT id
                    FROM Menü
                    WHERE id >= 201 AND id < 300
                    ORDER BY id DESC''')
    utolso_id=cursor.fetchone()
    if utolso_id:
        return utolso_id[0]
    else: return None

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
        #print (x,y)
        if italok_id()==None:
            id=201
        else: id=italok_id()+1
        print(f"az új id: {id}")
        cursor.execute('''
            INSERT OR IGNORE INTO Menü (id, neve, ára)
            VALUES (?,?,?)''', (id,x,y))
    
    conn.commit()


def menü_all():
    cursor.execute('''
        SELECT *
        FROM Menü
        ORDER by Menü.id''')

    kaják=cursor.fetchall()
    for row in kaják:
        id, név, ár=row
        print(f"{id} {név} ár: {ár}")
    return kaják



def Italmenü_all():
    cursor.execute('''
        SELECT Ital_menü.id, Ital_menü.neve, Ital_menü.ára
        FROM Ital_menü
        ORDER by Ital_menü.id''')

    italok=cursor.fetchall()
    return italok






#
# 
# ############################### 
#   Vendégek leültetése  #
# ###############################
# 
# Vednéglátóhely asztalszámának beállítása
def asztalszám_config():
    asztalszám=int(input("Hány asztal áll rendelkezésre?"))
    print(f"Az ön vendéglőjében {asztalszám} db asztal áll rendelkezésre")
    return asztalszám


# Asztaltábla beállítása
def Asztaltábla_config():
    asztalszám=asztalszám_config()
    for x in range(1, asztalszám+1):
        cursor.execute('''
            INSERT OR IGNORE INTO Asztal (Asztalszám, Vendégszám)
                       VALUES (?, ?)''', (x,0))
    conn.commit()
    print(f"{x} számú asztalt rögzítettem a rendszerben")
    return asztalszám

def Asztaladatbázis_lekérdezés():
    cursor.execute('''
    SELECT Asztal.id, Asztal.Asztalszám, Asztal.Vendégszám
    FROM Asztal
    ORDER by id''')
    asztalok=cursor.fetchall()
    return asztalok

def összes_asztal():
    asztalok=Asztaladatbázis_lekérdezés()
    for row in (asztalok):
        #print
        id, Száma, Vendégszám=row
        print(f"Asztalok: Id:{id} Asztalszám: {Száma} Vendégszám: {Vendégszám}")


def üres_asztalok():
    asztalok=Asztaladatbázis_lekérdezés()
    lst_üres=[]
    for row in asztalok:
        id, Száma, Vendégszám=row

        if Vendégszám<1:
            lst_üres.append(Száma)
    return lst_üres

def foglalt_asztalok():
    asztalok=Asztaladatbázis_lekérdezés()
    lst_foglalt=[]
    for row in asztalok:
        id, Száma, Vendégszám=row
        if Vendégszám>0:
            lst_foglalt.append({Száma: Vendégszám})
    if len(lst_foglalt)<1:
        print("Jelenleg nincs foglalt asztalunk.")
    
    return lst_foglalt

def összes_asztal_allapota():
    üresek=üres_asztalok()
    foglaltak=foglalt_asztalok()
    print(f"Szabad asztalok:", üresek)
    print("Foglalt asztalok:")
    for x in foglaltak:
        for y,z in x.items():
            print(f"Asztalszám {y}, Vendégszám {z}")

    
    
#############################
#                           #
#   Vendégérkezés metódus   #
#                           #
#############################
#  #
        

def Vendegerkezes():
    print("Hány vendég érkezet?")
    vendegszam=int(input())
    print("Melyik asztalhoz szeretnéd leültetni?")
    print("Jelenleg ezek az asztalok szabadok:", üres_asztalok())
    asztalszám=int(input("Választot asztal:"))
    cursor.execute('''
        Update Asztal
        SET Vendégszám = ?
        WHERE Asztalszám = ?''', (vendegszam, asztalszám))
    conn.commit()
    print(f"{vendegszam} számú vendéget leültettünk a {asztalszám} számú asztalhoz")



#asztal1=Asztal(2)

def Asztaltörlés(asztalszám):

    cursor.execute('''
        DELETE FROM Asztal  
        WHERE Asztalszám = ?
    ''', (asztalszám,))
    print (f"Töröltem a {asztalszám} számú asztalt")
    conn.commit()



#
# 
# ###########################################################
#   Random asztal generáló az asztal class tesztelésére.    #
# ###########################################################
# #




def asztaltörlés_full():
    cursor.execute('''
        DELETE FROM Asztal''')
    conn.commit()
    print ("Asztalok törölve!")


#########################
#                       #
#   Rendelés metódus    #
#                       #
######################### 
# #

def rendelés_visszaadás(asztalszám, kaja_id):
    cursor.execute('''
                    SELECT asztal_szám, neve, ételmennyiség
                    FROM Rendelés
                    JOIN Étel_menü ON étel_id= Étel_menü.id
                    WHERE asztal_szám=? AND étel_id=? ''', (asztalszám, kaja_id))
    frissített_rendelés=cursor.fetchall()
    for row in frissített_rendelés:
        Asztalszám, kajanév, étel_menny, =row
        print(f"Ehhez az asztalhoz {Asztalszám} ezt a rendelést {kajanév} adtam hozzá")

def ételrendelés_felvitel(ételek, asztalszám):

    for y in ételek:
        cursor.execute('''
            SELECT étel_id
            FROM Rendelés
            WHERE asztal_szám = ?''', (asztalszám,))
        mármegrendelt=cursor.fetchall()
        if y in mármegrendelt:
            cursor.execute('''
                UPDATE Rendelés
                SET Ételmennyiség = Ételmennyiség +1
                WHERE asztal_szám=? AND étel_id= ?''', (asztalszám, y))           
        else:
            cursor.execute('''
                       INSERT INTO Rendelés (asztal_szám, étel_id, ételmennyiség)
                       VALUES (?, ?, ?) ''', (asztalszám, y, 1))
        #print(f"Új megrendelés felvitele: {y} Asztalszám: {asztalszám}")
    rendelés_visszaadás(asztalszám,y)    
    conn.commit()





def ételid_bekérés():
    print("Add meg a kívánt ételek id-ját( ha kész van nyomd meg a q-t)")
    rendelés=[]
    while True:
        adat=input("Étel_id:")
        if adat.lower()=="q":
            break
        try:
            ételid=int(adat)
            rendelés.append(ételid)
        except ValueError:
            print("Ez nem egy érvényes ételnek az id-ja. Kérlek próbáld újra.")
    return rendelés



def Rendeles_bekérés():
    asztalszám=int(input("Melyik asztalhoz tartozik a megrendelés"))
    print("Mit szeretnél enni?", menü_all())
    ételrendelés_felvitel(ételid_bekérés(), asztalszám)
    

#
# 
# Itallapot és az étlapot össze kell vonni, mert ez így túl macerás és semmi sem indokolja, hogy külön legyen. 
# ID-ket nem autoincrementbe kell megadni és unique-é kell tenni így nem lesz ütközés a menün a számok miatt.
# 
# #



#asztaltörlés_full()

#ital_adatbázis()
#étel_adatbázis()
menü_all()
#Asztaltábla_config()
#print(Asztaladatbázis_lekérdezés())


#összes_asztal()
#print(üres_asztalok())
#print("Foglalt asztalok:", foglalt_asztalok())
#Vendegerkezes()
#összes_asztal_allapota()


#Asztaladatbázis_lekérdezés()

#Rendeles_bekérés()





#
# #


# #
# #
#Menükiiratás()