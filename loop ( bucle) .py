fructe = ["mere", "pere", "banane"]

for fruct in fructe:
    print("Îmi plac", fruct)
    
    numar = 1
-------------------------------------------------------------
while numar <= 3:
    print("Numărul este:", numar)
    numar += 1
------------------------------------------------------------
    for i in range(1, 6):
    if i == 3:
        continue
    if i == 5:
        break
    print(i)