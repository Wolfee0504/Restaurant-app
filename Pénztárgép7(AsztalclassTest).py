# Asztal class generálás
class Asztal:
   
   def __init__(self, szám, rendelés, számla):
     self.szám=szám
     self.rendelés=rendelés
     self.számla= számla

def uj_vendég():
    szám=int(input("Melyik asztalhoz ültetted le (1-9)?"))
    rendelés= Rendelés()
    számla= Fizetés(rendelés)
    foglalt_asztal= Asztal(szám, rendelés, számla)
    foglalt_asztalok_list.append(foglalt_asztal)
        
      
foglalt_asztalok_list=[]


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

# Funkció az étel árának kiszámításához / ha rossz az étel akkor új bekérése
def étel_értéke (x):
    x=x.split()
    számla=0
    for termék in x:
      if termék in étel_árak:
          számla += étel_árak[termék]
          print(termék, ":", étel_árak[termék], "Forint")
      
      else: 
         print("Hiányzó termék:", termék,)
         új_termék= input("Kérem adjon meg új terméket:")
         számla+=étel_értéke(új_termék)

    return számla

# Funkció az ital árának kiszámításához / ha rossz az ital akkor új bekérése
def ital_értéke (y):
    y=y.split()
    számla=0
    for termék in y:
      if termék in ital_árak:
          számla += ital_árak[termék]
          print(termék, ":", ital_árak[termék], "Forint")
          
      else: 
         print("Hiányzó termék:", termék,)
         új_termék= input("Kérem adjon meg új terméket:")
         számla+=ital_értéke(új_termék)
         
    return számla

#Kedvezmény funkció  
      
def Kedvezmény (x):    
    while True: 
      discount=input("Van kedvezmény?(Igen/Nem):")
      if discount=="Igen":
          Kedvezmény_kiszámítás(x)
          break
      elif discount=="Nem": 
          végösszeg=x
          print("Végösszeg:", végösszeg, "Forint")
          break
      else:
          print("Akko most Igen vagy Nem? Ne idegesítsé már!!!")

# Kedvezmény mértékének kiszámítása
def Kedvezmény_kiszámítás (x):
    százalék=int(input("Hány százalékos a kedvezény?"))
    kedvezményes_ár=float(x - (x*(százalék/100)))
    végösszeg=print("Végösszeg:", round(kedvezményes_ár), "Forint", "(Kedvezményes ár kerekítés nélkül",kedvezményes_ár, ")")
    return végösszeg

    

    

#Rendelés Felvétele
def Rendelés(): 
   
   while True:
    étel_rendelés= input("Mit szeretnél enni?")
    if étel_rendelés in étel_árak:
      print("Köszönjük!")
      break
    else:
      print(f"Sajnos ilyen ételünk nincs, kérlek nézd meg az étlapot {étel_árak}")
      
   while True:
    ital_rendelés= input("Mit szeretnél inni?")
    if ital_rendelés in ital_árak:
        print("Köszönjük!")
        break
    else:
        print(f"Sajnos ilyen ételünk nincs, kérlek nézd meg az étlapot {ital_árak}")
   print(étel_rendelés, ital_rendelés)
   return étel_rendelés, ital_rendelés



#Számla kiszámítása
def Fizetés (x):
   részösszeg= étel_értéke(x[0]) + ital_értéke(x[1])
   print("Részösszeg:", részösszeg, "Forint")
   Végösszeg= Kedvezmény(részösszeg)
   return Végösszeg


Vendégszám=int(input("Hány vendég jött éppen?"))

for x in range(Vendégszám):
   uj_vendég()

for x in enumerate(foglalt_asztalok_list, 1):
   print(f"Asztal {x}")
   