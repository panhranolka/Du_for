# Naprogramuj funkciu, ktorá v intervale od  <začiatok,  koniec>  zistí počet čísel, ktoré sú deliteľné ôsmimi
z = int(input("Zadaj zaciatok intervalu "))
k = int(input("Zadaj koniec intervalu "))
pocet = 0
for i in range(z, k+1):
    if i % 8==0:
        pocet += 1
print (pocet)