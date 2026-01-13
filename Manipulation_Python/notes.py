# 3. Lire le contenu du fichier et l’afficher dans le terminal.

with open("note.txt", encoding="utf-8") as note:
    print(note.read())

# 4. Ajouter une nouvelle ligne sans supprimer les précédentes.

with open("note.txt", "a") as note:
    note.write("nouveau texte ajouter comme demander sur la question ")
    print(note)
with open("note.txt","r", encoding="utf-8") as note:
    print(note.read())

# 5. Supprimer la dernière ligne du fichier

with open('note.txt', 'r') as note:
    lignes = note.readlines() # Lit toutes les lignes et les stocke dans une liste
if lignes: # Vérifie que le fichier n'est pas vide
    lignes.pop() # Supprime le dernier élément (la dernière ligne)
with open('note.txt', 'w') as note:
    note.writelines(lignes) # Réécrit les lignes restantes dans le fichier

# 6.Gérer le cas où le fichier n’existe pas.

try:
    with open("note.txt", "r", encoding="utf-8") as note:
        config = note.load(note)
except FileNotFoundError:
    print("Pas de fichier de configuration, utilisation des valeurs par défaut.")
    config = {}
