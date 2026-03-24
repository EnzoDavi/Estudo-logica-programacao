import random
lista = [0,1,2,3,4,5]
while True:
    n = random.choice(lista)
    v = int(input("escolha um numero: "))
    if v == n:
        print("ganhor")
    else:
        print("perdeu")