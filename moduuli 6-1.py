#funktio joka palauttaa paluuarvona silmäluvun random, noppaaa niin kauan ett' saa 6
import random

def silmäluku():
    luku = random.randint(1,6)
    return luku

#pääohjelma

while True:
    luku = silmäluku()
    print(luku)
    if luku == 6:
        print("Jee saatiin luku 6")
        break

