# Essaie le programme avec 0, 7, -4, puis 17, 18 et 19.
nb = int(input("Saisis un nombre : "))
if nb % 2 == 0:
    print("Le nombre est pair.")
else:
    print("Le nombre est impair.")

note = int(input("Saisis une note : "))
if note >= 0 and note <= 20 :
    if note >= 10:
        print("La note est supérieure ou égale à 10.")
    elif note >= 14:
        print("La note est supérieure ou égale à 14.")
    else:
        print("La note est inférieure à 10.")
else :
    print("La note est hors de l'intervalle de 0 à 20.")
