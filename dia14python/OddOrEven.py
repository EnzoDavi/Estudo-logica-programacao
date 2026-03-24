import random
cont = 0
while True:
    Cnum = random.choice([0,1,2,3,4,5,6,7,8,9,10])
    num = int(input("escolha um numero: "))
    IP = str.upper(input("[P/I]"))
    if IP == "P" and (num+Cnum) % 2 == 0:
        print(f"vc: {num}\ncomputador: {Cnum}\n{num} + {Cnum} {num+Cnum} é par, vc venceu")
        cont += 1
    if IP == "I" and (num+Cnum) % 2 == 1:
        print(f"vc: {num}\ncomputador: {Cnum}\n{num} + {Cnum} {num+Cnum} é impar, vc venceu")
        cont += 1
    if IP == "P" and (num+Cnum) % 2 == 1:
        print(f"vc: {num}\ncomputador: {Cnum}\n{num} + {Cnum} {num+Cnum} é impar, vc perdeu")
        break
    if IP == "I" and (num+Cnum) % 2 == 0:
        print(f"vc: {num}\ncomputador: {Cnum}\n{num} + {Cnum} {num+Cnum} é par, vc perdeu")
        break
print(f"sua sequencia de vitorias foi: {cont}")