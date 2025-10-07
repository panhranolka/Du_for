# vypíš čísla od 1-N odzadu, za sebou. Ak N=5 , výsledok by mal byť: 5,4,3,2,1
N = 5
for i in range (N, 0, -1):
    if i == 1:
        print(i)
    else:
        print(i, end=", ")