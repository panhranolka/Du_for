# Naprogramuj funkciu , ktorá sčíta dokopy čísla od 1 do N. (N -parameter funkcie)
N = int(input("Zadaj koniec intervalu "))
pocet = 0
for i in range(1, N+1):
    pocet += i 
print (pocet)