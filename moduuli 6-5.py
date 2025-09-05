#Kirjoita funktio, joka saa parametrinaan listan kokonaislukuja.
# Ohjelma palauttaa toisen listan, joka on muuten samanlainen kuin parametrina saatu lista
# paitsi että siitä on karsittu pois kaikki parittomat luvut. Kirjoita testausta varten pääohjelma,
# jossa luot listan, kutsut funktiota ja tulostat sen jälkeen sekä alkuperäisen että karsitun listan.
def lasku(luvut, luvut2):
    return luvut, luvut2

#pääohjelma
luvut = []
luvut2 = []
while True:
    luvut.append(int(input("Anna luku:  ")))
    print(luvut)
    if luvut % 2 == 0:
        print
