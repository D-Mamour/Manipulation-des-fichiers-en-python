# 7. Créer un dictionnaire Python représentant une personne :

presentation={
    "nom": "Mamour",
    "prenom": "Dione",
    "maricule": 12345
}

# 8. Sauvegarder ce dictionnaire dans un fichier data.json.

import json
with open("fichiers.json", "w") as fichier:
    json.dump(presentation, fichier, indent=4)


# 9. Lire le fichier JSON et afficher les données.

with open("fichiers.json", "r") as fichier:
    contenue = json.load(fichier)
    print(contenue)

# 10. Modifier une valeur (ex : matricule).


# 11. Vérifier que la modification est conservée après relance du programme.
