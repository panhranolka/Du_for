# Naprogramuj funkciu, ktorá pre dané x z intervalu <1,20> bude počítať funkčné hodnoty podľa predpisu y= (x**2-1)/(x-3) . 
# Uvedomte si, že nulou sa nemôže deliť. T.j. pre x=3 funkcia nie je definovaná.
for x in range(1, 20+1):
    if x == 3:
        print("funkcia nie je definovaná")
    else:
        y = (x**2-1) / (x-3)
        print("x =", x, "y =",y)