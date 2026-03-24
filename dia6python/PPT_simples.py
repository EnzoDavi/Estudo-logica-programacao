import random

você = 1
inimigo = 1
P_seu = 0
P_inimigo = 0

print("1-pedra\n2-papel\n3-tesoura")

while True:
    você = int(input("seu número: "))
    inimigo = int((random.randint(1,3)))
    
    match você:
        case 1:
            print("vc: pedra")
        case 2:
            print("vc: papel")
        case 3:
            print("vc: tesoura")
    
    match inimigo:
        case 1:
            print("inimigo: pedra")
        case 2:
            print("inimigo: papel")
        case 3:
            print("inimigo: tesoura")
    
    if você == 1 and inimigo == 2:
        print("pedeu")
        P_inimigo = P_inimigo + 1
    elif você == 1 and inimigo == 3:
        print("venceu")
        P_seu = P_seu + 1
    elif você == 2 and inimigo == 3:
        print("perdeu")
        P_inimigo = P_inimigo + 1
    elif você == 2 and inimigo == 1:
        print("venceu")
        P_seu = P_seu + 1
    elif você == 3 and inimigo == 1:
        print("perdeu")
        P_inimigo = P_inimigo + 1
    elif você == 3 and inimigo == 2:
        print("venceu")
        P_seu = P_seu + 1
    else:
        print("empate")