# Naprogramuj funkciu, ktorá vypíše pre čísla od <odkiaľ> <pokial> aj ich druhé odmocniny (zaokrúhlené na 2 des.miesta).
#  Pričom hodnoty <odkiaľ> <pokial> sú parametre funkcie.
import math
odkiaľ = int(input("Zadaj 1. cislo intervalu "))
pokiaľ = int(input("Zadaj 2. cislo intervalu "))
for i in range(odkiaľ, pokiaľ+1):
    odmocnina = round(math.sqrt(i), 2)
    print(i, odmocnina)