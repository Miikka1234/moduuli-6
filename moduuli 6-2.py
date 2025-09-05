#tyädennetään edellistä niin että tahkojen määrä voi muuttua

#heittää noppaa ja apaluttaa saadun luvun
#tahkojen määrä annEtaan paramgtereinä(tahkot)

import random

def silmäluku(tahkot):
    luku = random.randint(1,tahkot)
    return luku

#pääohjelma
tahkot = int(input("Tahkot: "))
while True:
    luku = silmäluku(tahkot)
    print(luku)
    if luku == tahkot:
        break
#Heitää noppaa niin kauan kunnes nopan maksimi silmäluku saadaan.