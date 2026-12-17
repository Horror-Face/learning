"""La ludothèque du cégep — fichier de départ (examen synthèse sommatif).

Complète chaque fonction marquée « À compléter ». Ne modifie pas les fonctions
fournies (lire_entier et lire_texte). Renomme ce fichier ludotheque.py.

Auteur : Raphaël Desjardins
"""

import json
from pathlib import Path

# ---------------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------------
DOSSIER = Path(__file__).parent
CHEMIN_CSV = DOSSIER / "jeux.csv"
CHEMIN_JSON = DOSSIER / "ludotheque.json"
NB_CHAMPS = 6
TARIF_PAR_JOUR = 0.50
DUREE_MAX_JOURS = 14
MAX_JOUEURS = 20


# ---------------------------------------------------------------------------
# Partie A — Programme principal et menu
# ---------------------------------------------------------------------------
def main():
    """Charge la collection, affiche le menu, puis sauvegarde en quittant."""
    jeux = charger_jeux(CHEMIN_CSV)
    print(f"{len(jeux)} produit(s) chargé(s).")

    choix = None
    while choix != 0:
        print()
        print("1. Jeux  2. Emprunter  3. Pour un groupe  "
              "4. Emprunts par catégorie  0. Quitter")
        choix = lire_entier("Votre choix : ", 0, 4)

        if choix == 1:
            afficher_jeux(jeux)
        elif choix == 2:
            emprunter(jeux)
        elif choix == 3:
            fonctionalité_bloque()
        elif choix == 4:
            afficher_emprunts_par_categorie(jeux)

    sauvegarder_json(CHEMIN_JSON, jeux)
    print(f"Inventaire sauvegardé dans {CHEMIN_JSON.name}. Joyeuses fêtes!")

# ---------------------------------------------------------------------------
# Partie B — Fonctions sur un jeu (dictionnaire)
# ---------------------------------------------------------------------------
def creer_jeu(code, titre, categorie, joueurs_max, exemplaires, empruntes):
    """Renvoie un dictionnaire qui représente un jeu de société."""
    return {
        "code": code,
        "titre": titre,
        "categorie": categorie,
        "joueurs_max": joueurs_max,
        "exemplaires": exemplaires,
        "empruntes": empruntes,
    }


def disponibles(jeu):
    """Renvoie le nombre d'exemplaires disponibles pour ce jeu."""
    return jeu["exemplaires"] - jeu["empruntes"]


def emprunter(jeu):
    """Emprunte un exemplaire du jeu s'il en reste un.

    Args:
        jeu (dict): dictionnaire du jeu.

    Returns:
        bool: True si l'emprunt a été fait, False sinon.
    """
    exemplaires = jeu["exemplaires"]
    if exemplaires >= 1:
        jeu["exemplaires"] -= 1
        jeu["empruntes"] += 1
        return True
    return False    

    # if jeu["empruntes"] == 1 :
    #     jeu["exemplaires"]
    #     return True
    # return False


def formater_jeu(jeu):
    """Renvoie une chaîne résumant le jeu (ex. 'J01 - Catan (2/3 disponibles)')."""
    return f"{jeu['code']} - {jeu['titre']} ({jeu['exemplaires']} en stock)"

# ---------------------------------------------------------------------------
# Partie C — Charger le fichier CSV
# ---------------------------------------------------------------------------
def jeu_depuis_ligne(ligne):
    """Crée un dictionnaire de jeu à partir d'une ligne CSV, ou renvoie None si elle est invalide."""
    champs = ligne.strip().split(",")
    if len(champs) != NB_CHAMPS:
        return None

    code, nom, categorie, joueurs_max, texte_exemplaire, texte_empruntes = champs
    try:
        exemplaire = float(texte_exemplaire)
        empruntes = int(texte_empruntes)
    except ValueError:
        return None

    if exemplaire < 0 or empruntes < 0:
        return None

    return creer_jeu(code, nom, categorie, joueurs_max, exemplaire, empruntes)  # À compléter


def charger_jeux(chemin):
    """Renvoie la liste des jeux du fichier CSV (liste vide si le fichier est absent)."""
    jeux = []
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            fichier.readline()  # saute l'en-tête (ligne 1)
            for numero, ligne in enumerate(fichier, start=2):
                jeu = jeu_depuis_ligne(ligne)
                if jeu is None:
                    print(f"Avertissement : ligne {numero} invalide, rejetée.")
                else:
                    jeux.append(jeu)
    except FileNotFoundError:
        print(f"Erreur : le fichier {chemin.name} est introuvable.")
    return jeux


# ---------------------------------------------------------------------------
# Partie D — Chercher un jeu
# ---------------------------------------------------------------------------
def chercher_jeu(jeux, code):
    """Renvoie le jeu qui a ce code (majuscules ou minuscules), ou None."""
    code_recherche = code.upper()
    for jeu in jeux:
        if jeu["code"].upper() == code_recherche:
            return jeu
    return None

# ---------------------------------------------------------------------------
# Partie E — Afficher la collection
# ---------------------------------------------------------------------------
def afficher_jeux(jeux):
    """Affiche le tableau aligné des jeux et le total des exemplaires disponibles."""
    if len(jeux) == 0:
        print("inventaire de jeu vide")
        return

    separateur = "-" * 90
    print()
    print(f"{'Code':<6}{'titre':<26}{'Catégorie':<14}"
          f"{'joueurs_max':>14}{'exemplaires':>12}{'empruntes':>10}")
    print(separateur)

    total = 0
    for jeu in jeux:
        disponibilite = disponibles(jeu)
        total += disponibilite
        print(f"{jeu['code']:<6}{jeu['titre']:<26}"
              f"{jeu['categorie']:<14}{jeu['joueurs_max']:>12}"
              f"{jeu['exemplaires']:>10}{jeu['empruntes']:>10.2f}")

    print(separateur)
    print(f"{'disponibilité :':<56}{total:>10.2f}")

# ---------------------------------------------------------------------------
# Partie F — Jeux pour un groupe
# ---------------------------------------------------------------------------
def jeux_pour_groupe(jeux, nb_joueurs, seulement_disponibles=True):
    """Renvoie la liste des jeux qui acceptent nb_joueurs (disponibles seulement, par défaut)."""
    pour_groupe = []
    for jeu in jeux:
        if jeu["joueurs_max"] < nb_joueurs:
            pour_groupe.append(jeu)
            seulement_disponibles
    return pour_groupe

def afficher_jeux_pour_groupe(jeux, nb_joueurs):
    """Demande la taille du groupe et affiche les jeux disponibles qui conviennent."""
    pour_groupe = jeux_pour_groupe(jeux, nb_joueurs)
    print()
    if len(pour_groupe) == 0:
        print("Aucun jeu pour groupe.")
        return

    print("Jeux pour groupe :")
    for jeu in pour_groupe:
        print(formater_jeu(jeu))
        
        
def fonctionalité_bloque():
    print("Fonctionnalité en dévelopement, veuiller attendre quelque mois")

# ---------------------------------------------------------------------------
# Partie G — Emprunts par catégorie
# ---------------------------------------------------------------------------
def emprunts_par_categorie(jeux):
    """Renvoie un dictionnaire {catégorie: nombre d'exemplaires empruntés}."""
    emprunt = {}
    for jeu in jeux:
        categorie = jeu["categorie"]
        emprunt[categorie] = emprunt.get(categorie, 0) + emprunt(jeu)
    return emprunt


def afficher_emprunts_par_categorie(jeux):
    """Affiche les emprunts de chaque catégorie, du plus grand nombre au plus petit."""
    valeurs = emprunts_par_categorie(jeux)
    classement = sorted(valeurs.items(), key=lambda paire: paire[1],
                        reverse=True)

    print()
    print("Valeur par catégorie")
    for categorie, valeur in classement:
        print(f"{categorie:<15}{valeur:>8.2f} $")


# ---------------------------------------------------------------------------
# Partie H — Sauvegarder en JSON
# ---------------------------------------------------------------------------
def sauvegarder_json(chemin, jeux):
    """Écrit la liste de dictionnaires jeux dans le fichier JSON."""
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(jeux, fichier, indent=4, ensure_ascii=False)
    

# ---------------------------------------------------------------------------
# Saisies (FOURNIES — ne pas modifier)
# ---------------------------------------------------------------------------
def lire_entier(message, minimum, maximum):
    """Demande un entier entre minimum et maximum, jusqu'à ce qu'il soit valide."""
    while True:
        texte = input(message).strip()
        try:
            valeur = int(texte)
            if minimum <= valeur <= maximum:
                return valeur
            print(f"Erreur : entrez un nombre entre {minimum} et {maximum}.")
        except ValueError:
            print("Erreur : ce n'est pas un nombre entier.")


def lire_texte(message):
    """Demande un texte non vide et le renvoie sans espaces autour."""
    texte = input(message).strip()
    while texte == "":
        print("Erreur : ce champ est obligatoire.")
        texte = input(message).strip()
    return texte


# ---------------------------------------------------------------------------
# Partie I — Emprunter un jeu
# ---------------------------------------------------------------------------
def emprunter_jeu(jeux):
    """Demande un code et une durée, fait l'emprunt et affiche le coût de location."""
    print()
    code = lire_texte("Code de produit : ")
    jeu = chercher_jeu(jeux, code)

    if jeu is None:
        print("Erreur : aucun jeu avec ce code.")
    elif jeu["quantite"] == 0:
        print("Ce jeu est en rupture de stock.")
    else:
        quantite = lire_entier(f"Quantité (1 à {jeu['quantite']}) : ",
                               1, jeu["quantite"])
        total = quantite * jeu["prix"] * (1 + TARIF_PAR_JOUR)
        if emprunter(jeu, quantite):
            print(f"Vente : {quantite} x {jeu['nom']} = "
                  f"{total:.2f} $ (taxes incluses)")


if __name__ == "__main__":
    main()
