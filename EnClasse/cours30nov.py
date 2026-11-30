chats = {"nom": "cocotte", "age":28}

liste_etudiants = [0]
etudiant = {"nom":"david", "notes": [100,100,100]}
liste_etudiants.append(etudiant)
liste_etudiants.append({"nom": "benoit", "notes":[100,10,90]})

for etudiant in liste_etudiants:
    print(f"{etudiant["nom"]} ")

print(f"nom: {chats["nom"]} age: {chats["age"]}")