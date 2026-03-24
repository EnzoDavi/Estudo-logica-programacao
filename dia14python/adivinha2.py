import random
numero = random.choice([1,2,3,4,5,6,7,8,9,10])
palpite = int(input("tente advinhar o número de 1 a 10 que eu pensei "))
tentativa = 1
while palpite != numero:
    while numero > palpite:
        palpite = int(input("meu numero é maior... tente de novo "))
        tentativa += 1
    while numero < palpite and palpite < 11:
        palpite = int(input("meu número é menor... tente de novo "))
        tentativa += 1
    while palpite > 10:
        palpite = int(input("esse número é muito alto "))
        tentativa += 1
if palpite == numero:
    print(f"vc venceu com {tentativa} tentativas")