#Kirjoita funktio, joka saa parametrinaan listan kokonaislukuja.
# Ohjelma palauttaa listassa olevien lukujen summan.
# Kirjoita testausta varten pääohjelma, jossa luot listan,
# kutsut funktiota ja tulostat sen palauttaman summan.
def lasku(luvut):
    summa = sum(luvut)
    return summa


#PÄÄOHJELMA
luvut = []
while True:
    luvut.append(int(input("Anna luku:  ")))
    print("Tässä lukujen summa", int(lasku(luvut)))


