idades = []
Vidade = 0
Vnome = "sla"
Ngarotas = 0
for x in range(1,5):
    print("-=-"*10,f"{x}° pessoa" "-=-"*10)
    nome = input("nome: ")
    idade = int(input("idade: "))
    sexo = input("M/F: ")
    idades.append(idade)
    if sexo == "M" and idade > Vidade:
        Vidade = idade
        Vnome = nome
    if sexo == "F" and idade<20:
        Ngarotas+=1
print(f"a média de idades é {sum(idades)/len(idades)}\na homen mais velho tem {Vidade} anos e se chama {Vnome}\nexistem {Ngarotas} com menos de 20 anos")