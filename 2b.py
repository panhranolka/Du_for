#  Naprogramuj funkciu, ktorá vypíše čísla od 1-N, N je vstupný parameter
#  b) za sebou, pričom čísla budú oddelené čiarkou
N = int(input("Zadaj koniec intervalu "))
for i in range(1,N+1):
    if i < N:
        print(i, end=", ")
    else:
        print(i)