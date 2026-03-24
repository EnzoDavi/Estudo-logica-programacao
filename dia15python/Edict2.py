jogador = {}
lista = []
jogador['nome'] = input("nome do jogador: ")
jogador['jogos'] = int(input(f"quantos jogos o {jogador['nome']} participou? "))
for x in range(0,jogador['jogos']):
    lista.append(int(input(f"quantos gols no jogo {x + 1}? ")))
jogador['gols'] = lista
print(jogador)
print(sum(jogador['gols']))