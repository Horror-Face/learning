# Raphaël Desjardins
# 2026-12-15
# kiosque
import json
from pathlib import Path

# ---------------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------------
DOSSIER = Path(__file__).parent
CHEMIN_CSV = DOSSIER / "produits.csv"
CHEMIN_JSON = DOSSIER / "inventaire.json"
NB_CHAMPS = 5
TAUX_TAXES = 0.14975
SEUIL_COMMANDE = 5


# ---------------------------------------------------------------------------
# Partie A — Programme principal et menu
# ---------------------------------------------------------------------------
def main():
    produits = charger_produits(CHEMIN_CSV)
    print(f"{len(produits)} produit(s) chargé(s).")

    choix = None
    while choix != 0:
        print()
        print("1. Inventaire  2. Vendre  3. À commander  "
              "4. Valeur par catégorie  0. Quitter")
        choix = lire_entier("Votre choix : ", 0, 4)

        if choix == 1:
            afficher_inventaire(produits)
        elif choix == 2:
            vendre_produit(produits)
        elif choix == 3:
            afficher_a_commander(produits)
        elif choix == 4:
            afficher_valeur_par_categorie(produits)

    sauvegarder_json(CHEMIN_JSON, produits)
    print(f"Inventaire sauvegardé dans {CHEMIN_JSON.name}. Joyeuses fêtes!")


# ---------------------------------------------------------------------------
# Partie B — Fonctions sur un produit (dictionnaire)
# ---------------------------------------------------------------------------
def creer_produit(code, nom, categorie, prix, quantite):
    return {
        "code": code,
        "nom": nom,
        "categorie": categorie,
        "prix": prix,
        "quantite": quantite,
    }


def valeur_stock(produit):
    return produit["prix"] * produit["quantite"]


def vendre(produit, quantite):
    if 1 <= quantite <= produit["quantite"]:
        produit["quantite"] -= quantite
        return True
    return False


def formater_produit(produit):
    return f"{produit['code']} - {produit['nom']} ({produit['quantite']} en stock)"


# ---------------------------------------------------------------------------
# Partie C — Charger le fichier CSV
# ---------------------------------------------------------------------------
def produit_depuis_ligne(ligne):
    champs = ligne.strip().split(",")
    if len(champs) != NB_CHAMPS:
        return None

    code, nom, categorie, texte_prix, texte_quantite = champs
    try:
        prix = float(texte_prix)
        quantite = int(texte_quantite)
    except ValueError:
        return None

    if prix < 0 or quantite < 0:
        return None

    return creer_produit(code, nom, categorie, prix, quantite)


def charger_produits(chemin):
    produits = []
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            fichier.readline()  # saute l'en-tête (ligne 1)
            for numero, ligne in enumerate(fichier, start=2):
                produit = produit_depuis_ligne(ligne)
                if produit is None:
                    print(f"Avertissement : ligne {numero} invalide, rejetée.")
                else:
                    produits.append(produit)
    except FileNotFoundError:
        print(f"Erreur : le fichier {chemin.name} est introuvable.")
    return produits


# ---------------------------------------------------------------------------
# Partie D — Chercher un produit
# ---------------------------------------------------------------------------
def chercher_produit(produits, code):
    code_recherche = code.upper()
    for produit in produits:
        if produit["code"].upper() == code_recherche:
            return produit
    return None


# ---------------------------------------------------------------------------
# Partie E — Afficher l'inventaire
# ---------------------------------------------------------------------------
def afficher_inventaire(produits):
    if len(produits) == 0:
        print("L'inventaire est vide.")
        return

    separateur = "-" * 66
    print()
    print(f"{'Code':<6}{'Produit':<26}{'Catégorie':<14}"
          f"{'Prix':>8}{'Qté':>5}{'Valeur':>10}")
    print(separateur)

    total = 0
    for produit in produits:
        valeur = valeur_stock(produit)
        total += valeur
        print(f"{produit['code']:<6}{produit['nom']:<26}"
              f"{produit['categorie']:<14}{produit['prix']:>8.2f}"
              f"{produit['quantite']:>5}{valeur:>10.2f}")

    print(separateur)
    print(f"{'Valeur totale du stock :':<56}{total:>10.2f}")


# ---------------------------------------------------------------------------
# Partie F — Produits à commander
# ---------------------------------------------------------------------------
def produits_a_commander(produits, seuil=SEUIL_COMMANDE):
    a_commander = []
    for produit in produits:
        if produit["quantite"] < seuil:
            a_commander.append(produit)
    return a_commander


def afficher_a_commander(produits):
    a_commander = produits_a_commander(produits)
    print()
    if len(a_commander) == 0:
        print("Aucun produit à commander.")
        return

    print("Produits à commander :")
    for produit in a_commander:
        print(formater_produit(produit))


# ---------------------------------------------------------------------------
# Partie G — Valeur par catégorie
# ---------------------------------------------------------------------------
def valeur_par_categorie(produits):
    valeurs = {}
    for produit in produits:
        categorie = produit["categorie"]
        valeurs[categorie] = valeurs.get(categorie, 0) + valeur_stock(produit)
    return valeurs


def afficher_valeur_par_categorie(produits):
    valeurs = valeur_par_categorie(produits)
    classement = sorted(valeurs.items(), key=lambda paire: paire[1],
                        reverse=True)

    print()
    print("Valeur par catégorie")
    for categorie, valeur in classement:
        print(f"{categorie:<15}{valeur:>8.2f} $")


# ---------------------------------------------------------------------------
# Partie H — Sauvegarder en JSON
# ---------------------------------------------------------------------------
def sauvegarder_json(chemin, produits):
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(produits, fichier, indent=4, ensure_ascii=False)


# ---------------------------------------------------------------------------
# Saisies (FOURNIES — ne pas modifier)
# ---------------------------------------------------------------------------
def lire_entier(message, minimum, maximum):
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
    texte = input(message).strip()
    while texte == "":
        print("Erreur : ce champ est obligatoire.")
        texte = input(message).strip()
    return texte


# ---------------------------------------------------------------------------
# Partie I — Vendre un produit
# ---------------------------------------------------------------------------
def vendre_produit(produits):
    print()
    code = lire_texte("Code de produit : ")
    produit = chercher_produit(produits, code)

    if produit is None:
        print("Erreur : aucun produit avec ce code.")
    elif produit["quantite"] == 0:
        print("Ce produit est en rupture de stock.")
    else:
        quantite = lire_entier(f"Quantité (1 à {produit['quantite']}) : ",
                               1, produit["quantite"])
        total = quantite * produit["prix"] * (1 + TAUX_TAXES)
        if vendre(produit, quantite):
            print(f"Vente : {quantite} x {produit['nom']} = "
                  f"{total:.2f} $ (taxes incluses)")


if __name__ == "__main__":
    main()