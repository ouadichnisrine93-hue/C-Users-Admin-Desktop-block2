prix_compteur = int(input("saisir Prix au compteur : "))
heure = float(input("entre Heure (0 à 23) : "))
if prix_compteur <= 0 or heure < 0 or heure >23:
    print("les valeurs incorrecte.")
else:
    if heure >=20 or heure < 6 :
        prix_compteur = prix_compteur * 1.5
        print(f"À payer {prix_compteur}DH")