"""Le kiosque du marché de Noël — fichier de départ (examen synthèse formatif).

Complète chaque fonction marquée « À compléter ». Ne modifie pas les fonctions
fournies (lire_entier et lire_texte). Renomme ce fichier kiosque.py.

Auteur : <ton nom>
"""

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
    """Charge l'inventaire, répète le menu, puis sauvegarde en quittant."""
    pass  # À compléter


# ---------------------------------------------------------------------------
# Partie B — Fonctions sur un produit (dictionnaire)
# ---------------------------------------------------------------------------
def creer_produit(code, nom, categorie, prix, quantite):
    """Renvoie un dictionnaire qui représente un produit.

    Args:
        code (str): code du produit.
        nom (str): nom du produit.
        categorie (str): catégorie du produit.
        prix (float): prix unitaire.
        quantite (int): nombre d'unités en stock.

    Returns:
        dict: produit ayant les clés "code", "nom", "categorie", "prix" et
            "quantite".
    """
    pass  # À compléter


def valeur_stock(produit):
    """Renvoie la valeur du stock de ce produit (prix x quantité).

    Args:
        produit (dict): dictionnaire du produit.

    Returns:
        float: valeur du stock du produit.
    """
    pass  # À compléter


def vendre(produit, quantite):
    """Retire quantite du stock du produit si c'est possible.

    La vente est possible seulement si quantite est entre 1 et la quantité
    en stock. Rien n'est affiché.

    Args:
        produit (dict): dictionnaire du produit, modifié si la vente est faite.
        quantite (int): nombre d'unités vendues.

    Returns:
        bool: True si la vente a été faite, False sinon.
    """
    pass  # À compléter


def formater_produit(produit):
    """Renvoie une chaîne résumant le produit, sans l'afficher.

    Args:
        produit (dict): dictionnaire du produit.

    Returns:
        str: résumé, par exemple "B02 - Guirlande lumineuse (3 en stock)".
    """
    pass  # À compléter


# ---------------------------------------------------------------------------
# Partie C — Charger le fichier CSV
# ---------------------------------------------------------------------------
def produit_depuis_ligne(ligne):
    """Crée un dictionnaire de produit à partir d'une ligne CSV.

    La ligne est invalide si elle n'a pas exactement NB_CHAMPS champs, si le
    prix ou la quantité ne se convertit pas en nombre, ou si l'un des deux
    est négatif.

    Args:
        ligne (str): ligne du fichier, au format
            "code,nom,categorie,prix,quantite".

    Returns:
        dict | None: le produit, ou None si la ligne est invalide.
    """
    pass  # À compléter


def charger_produits(chemin):
    """Charge les produits du fichier CSV, sans la ligne d'en-tête.

    Affiche un avertissement avec le numéro de chaque ligne invalide
    (l'en-tête est la ligne 1), puis continue. Si le fichier est absent,
    affiche un message d'erreur.

    Args:
        chemin (Path): chemin du fichier CSV.

    Returns:
        list[dict]: produits valides (liste vide si le fichier est absent).
    """
    pass  # À compléter


# ---------------------------------------------------------------------------
# Partie D — Chercher un produit
# ---------------------------------------------------------------------------
def chercher_produit(produits, code):
    """Cherche un produit par son code, sans tenir compte de la casse.

    Args:
        produits (list[dict]): liste des produits.
        code (str): code recherché, en majuscules ou en minuscules.

    Returns:
        dict | None: le produit qui a ce code, ou None s'il n'existe pas.
    """
    pass  # À compléter


# ---------------------------------------------------------------------------
# Partie E — Afficher l'inventaire
# ---------------------------------------------------------------------------
def afficher_inventaire(produits):
    """Affiche le tableau aligné de l'inventaire et sa valeur totale.

    Args:
        produits (list[dict]): liste des produits.
    """
    pass  # À compléter


# ---------------------------------------------------------------------------
# Partie F — Produits à commander
# ---------------------------------------------------------------------------
def produits_a_commander(produits, seuil=SEUIL_COMMANDE):
    """Renvoie les produits dont la quantité est sous le seuil.

    Args:
        produits (list[dict]): liste des produits.
        seuil (int, optional): un produit est à commander si sa quantité est
            strictement inférieure à ce nombre. Par défaut SEUIL_COMMANDE.

    Returns:
        list[dict]: produits à commander.
    """
    pass  # À compléter


def afficher_a_commander(produits):
    """Affiche les produits à commander, un par ligne.

    Args:
        produits (list[dict]): liste des produits.
    """
    pass  # À compléter


# ---------------------------------------------------------------------------
# Partie G — Valeur par catégorie
# ---------------------------------------------------------------------------
def valeur_par_categorie(produits):
    """Calcule la valeur totale du stock de chaque catégorie.

    Args:
        produits (list[dict]): liste des produits.

    Returns:
        dict[str, float]: dictionnaire {catégorie: valeur totale du stock}.
    """
    pass  # À compléter


def afficher_valeur_par_categorie(produits):
    """Affiche la valeur du stock par catégorie, en ordre décroissant.

    Args:
        produits (list[dict]): liste des produits.
    """
    pass  # À compléter


# ---------------------------------------------------------------------------
# Partie H — Sauvegarder en JSON
# ---------------------------------------------------------------------------
def sauvegarder_json(chemin, produits):
    """Écrit la liste des produits dans un fichier JSON.

    Le fichier a une indentation de 4 et conserve les accents.

    Args:
        chemin (Path): chemin du fichier JSON.
        produits (list[dict]): liste des produits.
    """
    pass  # À compléter


# ---------------------------------------------------------------------------
# Saisies (FOURNIES — ne pas modifier)
# ---------------------------------------------------------------------------
def lire_entier(message, minimum, maximum):
    """Demande un entier jusqu'à ce que la saisie soit valide.

    Args:
        message (str): texte affiché pour demander la saisie.
        minimum (int): plus petite valeur acceptée.
        maximum (int): plus grande valeur acceptée.

    Returns:
        int: entier entre minimum et maximum, inclusivement.
    """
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
    """Demande un texte jusqu'à ce qu'il soit non vide.

    Args:
        message (str): texte affiché pour demander la saisie.

    Returns:
        str: texte saisi, sans les espaces autour.
    """
    texte = input(message).strip()
    while texte == "":
        print("Erreur : ce champ est obligatoire.")
        texte = input(message).strip()
    return texte


# ---------------------------------------------------------------------------
# Partie I — Vendre un produit
# ---------------------------------------------------------------------------
def vendre_produit(produits):
    """Demande un code et une quantité, puis fait la vente.

    Affiche le total taxes incluses, ou un message si le code n'existe pas
    ou si le produit est en rupture de stock.

    Args:
        produits (list[dict]): liste des produits.
    """
    pass  # À compléter


if __name__ == "__main__":
    main()
