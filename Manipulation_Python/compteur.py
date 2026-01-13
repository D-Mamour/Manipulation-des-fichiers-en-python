cpt = {
    "compteur": 0
}

import json

try:
    with open("data.json", "r") as data:
        valeur = json.load(data)
except FileNotFoundError:
    with open("data.json", "w") as data:
        json.dump(cpt, data, indent=4)

with open("data.json", "r") as data:
    print(valeur)


def augmenter_le_compteur():
    valeur["compteur"] += 1
    with open("data.json", "w") as data:
        json.dump(valeur, data, indent=4)

def diminuer_le_compteur():
    valeur["compteur"] -= 1
    with open("data.json", "w") as data:
        json.dump(valeur, data, indent=4)

while True :
    # print("Modication de l'etat")
    print(f"l'etat initiale du compteur est : {valeur["compteur"]}")
    
    print("""
          1.augmenter le compteur 
          2.diminuer le compteur
          3.quitter
          """)
    
    choix = input("veuillez saisir votre choix : ").strip()

    try:
        if choix == "1":
            augmenter_le_compteur()
        elif choix == "2":
            diminuer_le_compteur()
        elif choix == "3":
            print("merci a bientot")
            break
        else:
            print("veuillez faire un choix")
    except ValueError:
        print("veuillez faire un choix valide")