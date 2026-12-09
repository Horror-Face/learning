#Raphaël Desjardins
#2026-12-09
#TP3
from donnees_tp3 import (FREQUENCES)


def menu ():
    valide = False
    menu = 0
    while not valide:
        try:
            print("1 -")
            print("2 -")
            print("3 -")
            menu = int(input("qu'elle est votre choix ? :"))
        except ValueError:
            print("erreur")
        if menu > 3 or menu < 1:
            print("wrong")
        else :
            valide = True

def ajouter_note(notes):
    with open("tp3\CHANSON.csv", "w", encoding="utf-8") as fichier:
        fichier.write("Entrer un note\n")
