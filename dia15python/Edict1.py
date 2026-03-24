pessoa = {}
pessoa['nome'] = input("nome da pessoa: ")
pessoa['idade'] = 2024 - int(input("ano de nacimento: "))
pessoa['carteira'] = int(input("N° da certeira de trabalho[0 caso não tenha]: "))
if pessoa['carteira'] > 0:
    pessoa['ac'] = 2024 - int(input("ano de contratação: "))
    pessoa['salario'] = int(input("salário: "))
    print(f"a pessoa se chama {pessoa['nome']}\ntem {pessoa['idade']} anos\ncom o numero de {pessoa['carteira']}\ntrabalha há {pessoa['ac']}\ne ganha {pessoa['salario']}R$")
else:
    print(f"a pessoa se chama {pessoa['nome']}\ntem {pessoa['idade']} anos\ne não trabalha formalmente")