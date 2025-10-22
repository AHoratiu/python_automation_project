numeUtilizator = "Horatiu Anghelache"
scorUtilizator = 95
if scorUtilizator < 50:
    calificativ = "Eșec"
elif scorUtilizator >= 50 and scorUtilizator < 69:
    calificativ = "Suficient"
elif scorUtilizator >= 70 and scorUtilizator < 89:
    calificativ = "Bine"
else:
    calificativ = "Excelent"
    
print(f"Utilizatorul {numeUtilizator} ai obținut calificativul: {calificativ}.")
