#Raphaël Desjardins
#2026-12-09
#TP3


from donnees_tp3 import (FREQUENCES)

from colorama import Fore, Back, Style, init
init(autoreset=True)

import csv

def menu():
    valide = False
    menu_choix = 0
    while not valide:
        try:
            print("1. Afficher la chanson")
            print("2. Ajouter une note à la fin")
            print("3. Insérer une note")
            print("4. modifier une note")
            print("5. supprimer une note")
            print("6. Exporter un sapin")
            print("7. Recommencer la chanson")
            print("0. Quitter")             
            menu_choix = int(input("qu'elle est votre choix ? :"))
            if menu_choix > 7 or menu_choix < 0:
                print("nombre incorrect, recommence")
            else :
                valide = True
        except ValueError:
            print("Erreur: entrer invalide")
    return menu_choix


def ajouter_note(notes):
    print("essaie")    

def inserer_note(notes):
    print("essaie")    
    
def modifier_note(notes):
    print("essaie")    

def  supprimer_notes(notes):
    print("essaie")  

menu_choix = menu()

match menu_choix:
    case 1:
        print("hello")
    case 2:
        print("hola")
    case 3:
        print("bonjour")
    case 4:
        print("Привет")
    case 5:
        print("Ciao")
    case 6:
        print("Γειά σου")
    case 7:
        print("Cześć")
    case 0:
        print("c'est finis")
        SystemExit    
  

    





