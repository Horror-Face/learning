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
print(f"réussi, le choix ets {menu}")