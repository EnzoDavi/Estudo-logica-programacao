M18 = M = F20 = 0
print("-=-"*20)
while True:
    try:
        Ip = int(input("idade: "))
    except:
        print("digite um numero")
        break
    G = str.upper(input("[M]/[F]: "))
    if G != "M" and G != "F":
        print("valor incorreto")
        break
    print("-=-"*20)
    if G == "M":
        M += 1
    if G == "M" and Ip >= 18:
        M18 += 1
    if G == "F" and Ip <= 20:
        F20 += 1
    C = input("deseja continuar[S/N]? ")
    if C != "S":
        break
    print("-=-"*20)
print(f"foram registrador:\n{M18} homems com mais de 18 anos\n{M} homems\n{F20} mulheres com menos de 20 anos")