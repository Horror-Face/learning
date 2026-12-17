#Raphaël Desjardins
#2026-12-09
#TP3

import csv
import unicodedata
from pathlib import Path

from colorama import Fore, init

from donnees_tp3 import (
    CHANSON_DEPART,
    DUREE_CHANSON_MAX,
    DUREE_MAX,
    DUREE_MIN,
    DUREE_PAS,
    FREQUENCES,
    INTENSITE_MAX,
    INTENSITE_MIN,
    NOTES_MIN_SAPIN,
    SILENCE,
    SILENCE_MAX,
)
from utilitaires import lire_entier, lire_texte

init(autoreset=True)

DOSSIER = Path(__file__).parent
FICHIER_CSV = DOSSIER / "chanson.csv"
ENTETE_CSV = "note,intensite,duree"

CHOIX_QUITTER = 0
CHOIX_AFFICHER = 1
CHOIX_AJOUTER = 2
CHOIX_INSERER = 3
CHOIX_MODIFIER = 4
CHOIX_SUPPRIMER = 5
CHOIX_EXPORTER = 6
CHOIX_RECOMMENCER = 7


# ----------------------------------------------------------------------
# Messages
# ----------------------------------------------------------------------
def afficher_erreur(message):
    print(Fore.RED + message)


def afficher_succes(message):
    print(Fore.GREEN + message)


# ----------------------------------------------------------------------
# Validation
# ----------------------------------------------------------------------
def normaliser_nom(texte):
    sans_accent = unicodedata.normalize("NFD", texte)
    sans_accent = "".join(c for c in sans_accent if unicodedata.category(c) != "Mn")
    return sans_accent.replace(" ", "").upper()


def duree_valide(nom, duree):
    if duree < DUREE_MIN or duree > DUREE_MAX or duree % DUREE_PAS != 0:
        return False
    if nom == SILENCE and duree > SILENCE_MAX:
        return False
    return True


def duree_totale(notes):
    """Calcule la durée totale de la chanson en millisecondes."""
    total = 0
    for note in notes:
        total += note[2]
    return total


def note_depuis_texte(nom, intensite, duree):
    nom = normaliser_nom(nom)
    if nom not in FREQUENCES:
        return None
    try:
        intensite = int(intensite)
        duree = int(duree)
    except ValueError:
        return None
    if nom == SILENCE:
        intensite = INTENSITE_MIN
    if intensite < INTENSITE_MIN or intensite > INTENSITE_MAX:
        return None
    if not duree_valide(nom, duree):
        return None
    return [nom, intensite, duree]


# ----------------------------------------------------------------------
# Fichiers
# ----------------------------------------------------------------------
def ecrire_csv(notes):
    with open(FICHIER_CSV, "w", encoding="utf-8") as fichier:
        fichier.write(ENTETE_CSV + "\n")
        for note, intensite, duree in notes:
            fichier.write(f"{note},{intensite},{duree}\n")


def sauvegarder(notes):
    ecrire_csv(notes)
    afficher_succes(f"Chanson sauvegardée ({len(notes)} notes).")


def lire_csv():
    notes = []
    total = 0
    with open(FICHIER_CSV, "r", encoding="utf-8") as fichier:
        lecteur = csv.reader(fichier)
        next(lecteur, None)  # on saute l'en-tête
        for numero, ligne in enumerate(lecteur, start=2):
            if not ligne:
                continue
            note = None
            if len(ligne) == 3:
                note = note_depuis_texte(ligne[0], ligne[1], ligne[2])
            if note is None:
                afficher_erreur(f"Ligne {numero} ignorée (invalide) : {','.join(ligne)}")
            elif total + note[2] > DUREE_CHANSON_MAX:
                afficher_erreur(f"Ligne {numero} ignorée (chanson trop longue) : {','.join(ligne)}")
            else:
                notes.append(note)
                total += note[2]
    return notes


def demarrer():
    """Affiche le titre, crée chanson.csv au besoin, puis le lit.

    Returns:
        list: La chanson lue dans le fichier.
    """
    print(Fore.GREEN + "=== Spectacle de Noël : le sapin musical ===")
    # Un fichier absent (ou complètement vide) est considéré comme inexistant.
    if not FICHIER_CSV.exists() or FICHIER_CSV.stat().st_size == 0:
        ecrire_csv(CHANSON_DEPART)
        afficher_succes("chanson.csv créé avec la chanson de départ.")
    notes = lire_csv()
    print(f"{len(notes)} notes lues.")
    return notes


def demander_nom():
    while True:
        nom = normaliser_nom(lire_texte("Note (ex. MI4, ré5 ou - pour un silence) : "))
        if nom in FREQUENCES:
            return nom
        afficher_erreur("Erreur : note inconnue (DO à SI, octave 4 ou 5, DO6, ou -).")


def demander_duree(nom):
    maximum = SILENCE_MAX if nom == SILENCE else DUREE_MAX
    while True:
        duree = lire_entier(f"Durée en ms ({DUREE_MIN} à {maximum}) : ", DUREE_MIN, maximum)
        if duree % DUREE_PAS == 0:
            return duree
        afficher_erreur(f"Erreur : la durée doit être un multiple de {DUREE_PAS} ms.")


def demander_note():
    nom = demander_nom()
    if nom == SILENCE:
        intensite = INTENSITE_MIN
    else:
        intensite = lire_entier(
            f"Intensité en % ({INTENSITE_MIN} à {INTENSITE_MAX}) : ", INTENSITE_MIN, INTENSITE_MAX
        )
    duree = demander_duree(nom)
    return [nom, intensite, duree]


def depasse_duree(notes, note, remplace=None):
    total = duree_totale(notes) + note[2]
    if remplace is not None:
        total -= remplace[2]
    if total > DUREE_CHANSON_MAX:
        afficher_erreur(
            f"Erreur : la chanson dépasserait {DUREE_CHANSON_MAX // 1000} s. Note refusée."
        )
        return True
    return False

def ajouter_note(notes):
    note = demander_note()
    if depasse_duree(notes, note):
        return
    notes.append(note)
    sauvegarder(notes)


def inserer_note(notes):
    position = lire_entier(
        f"Position (1 = au début, {len(notes) + 1} = à la fin) : ", 1, len(notes) + 1
    )
    note = demander_note()
    if depasse_duree(notes, note):
        return
    notes.insert(position - 1, note)
    sauvegarder(notes)


def modifier_note(notes):
    if len(notes) == 0:
        afficher_erreur("Erreur : la chanson est vide, rien à modifier.")
        return
    numero = lire_entier("Numéro de la note à modifier : ", 1, len(notes))
    note = demander_note()
    if depasse_duree(notes, note, remplace=notes[numero - 1]):
        return
    notes[numero - 1] = note
    sauvegarder(notes)


def supprimer_note(notes):
    if len(notes) == 0:
        afficher_erreur("Erreur : la chanson est vide, rien à supprimer.")
        return
    numero = lire_entier("Numéro de la note à supprimer : ", 1, len(notes))
    notes.pop(numero - 1)
    sauvegarder(notes)


def compter_notes(notes):
    compte = {}
    for note in notes:
        nom = note[0]
        compte[nom] = compte.get(nom, 0) + 1
    return dict(sorted(compte.items(), key=lambda paire: paire[1], reverse=True))


def afficher_chanson(notes):
    print()
    print(f"{'#':>3}  {'Note':<5} {'Fréq. (Hz)':>10} {'Intensité':>10} {'Durée (ms)':>11}")
    print("-" * 44)
    for numero, (nom, intensite, duree) in enumerate(notes, start=1):
        frequence = FREQUENCES[nom]
        print(f"{numero:>3}  {nom:<5} {frequence:>10} {intensite:>9}% {duree:>11}")
    print("-" * 44)
    print(f"Nombre de notes : {len(notes)}")
    print(f"Durée totale    : {duree_totale(notes) / 1000:.2f} s")

    print()
    print("Répartition des notes :")
    print(f"{'Note':<5} {'Utilisations':>12}")
    for nom, nombre in compter_notes(notes).items():
        print(f"{nom:<5} {nombre:>12}")


def exporter_sapin(notes):
    if len(notes) < NOTES_MIN_SAPIN:
        afficher_erreur(
            f"Erreur : il faut au moins {NOTES_MIN_SAPIN} notes pour exporter "
            f"(il y en a {len(notes)})."
        )
        return
    ecrire_csv(notes)
    afficher_succes("Chanson exportée pour le sapin (chanson.csv).")


def recommencer(notes):
    notes.clear()
    ecrire_csv(notes)
    afficher_succes("Chanson vidée. chanson.csv ne contient que l'en-tête.")


# ----------------------------------------------------------------------
# Menu et programme principal
# ----------------------------------------------------------------------
def afficher_menu():
    print()
    print("===== MENU =====")
    print(f"{CHOIX_AFFICHER} - Afficher la chanson")
    print(f"{CHOIX_AJOUTER} - Ajouter une note à la fin")
    print(f"{CHOIX_INSERER} - Insérer une note")
    print(f"{CHOIX_MODIFIER} - Modifier une note")
    print(f"{CHOIX_SUPPRIMER} - Supprimer une note")
    print(f"{CHOIX_EXPORTER} - Exporter pour le sapin")
    print(f"{CHOIX_RECOMMENCER} - Recommencer la chanson")
    print(f"{CHOIX_QUITTER} - Quitter")


def main():
    notes = demarrer()
    choix = -1
    while choix != CHOIX_QUITTER:
        afficher_menu()
        choix = lire_entier("Votre choix : ", CHOIX_QUITTER, CHOIX_RECOMMENCER)
        if choix == CHOIX_AFFICHER:
            afficher_chanson(notes)
        elif choix == CHOIX_AJOUTER:
            ajouter_note(notes)
        elif choix == CHOIX_INSERER:
            inserer_note(notes)
        elif choix == CHOIX_MODIFIER:
            modifier_note(notes)
        elif choix == CHOIX_SUPPRIMER:
            supprimer_note(notes)
        elif choix == CHOIX_EXPORTER:
            exporter_sapin(notes)
        elif choix == CHOIX_RECOMMENCER:
            recommencer(notes)
    print("Joyeux Noël! 🎄")


if __name__ == "__main__":
    main()

