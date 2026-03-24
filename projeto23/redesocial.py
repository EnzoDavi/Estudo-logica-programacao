#dicionario base
instagram = {"Alice": ["senha123", 25, ["Bob", "Carlos"]],
    "Bob": ["bob_pass", 30, ["Alice", "Carlos", "Diana"]],
    "Carlos": ["passCarlos", 22, ["Alice"]],
    "Diana": ["diana123", 28, ["Bob"]],
    "Eve": ["evepass", 35, ["Carlos", "Diana", "Bob"]],
    "Frank": ["frankpass", 29, []],
    "Grace": ["gracepass", 24, ["Eve", "Alice", "Frank"]],
    "Hank": ["hankpass", 32, ["Grace", "Frank"]],
    "Ivy": ["ivypass", 27, ["Alice", "Hank"]],
    "Jack": ["jackpass", 31, ["Bob", "Carlos", "Diana"]]}

#função de acesso e asegurar que o acesso está correto (armazena o nome do usuario na função nome)
nome = input("nome: ")
senha = 0
conta = 3
while senha != instagram[nome][0]:
    if conta > 0:
        if conta == 3:
            senha = input("senha: ")
            conta -= 1
        else:
            senha = input(f"senha incorreta, tente novamente(você tem {conta} tentativas)\nsenha: ")
            conta -= 1
    else:
        print("acesso negado ¯\_(ツ)/¯")
        break

if senha == instagram[nome][0]:
    print(f"bem-vindo, {nome}")

def conta(nome):

while True:
    a = int(input("1 - lista de amigos\n2 - pesquisar alguem\n3 - recomendar alguem\n4 - redefinir senha\n5 - sair"))
    match a:
        case 1:
            