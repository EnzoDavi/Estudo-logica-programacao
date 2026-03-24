minha_string = " qualquer texto "

#deixar texto maiusculo/minusculo
print(minha_string.upper())
print(minha_string.lower())
#primeira letra maisculo
print(minha_string.capitalize())
#verificar de um texto é maisculo/minusculo(retorna valor booleano)
print(minha_string.isupper())
print(minha_string.islower())
#remover espaços no começo e no final do texto
print(minha_string.strip())
#substitui uma letra/palavra/parte do texto por outra(antigo, novo, N° que vai aterar(ñ obrigatorio))
print(minha_string.replace("q", "m", 1))
#contar quantas letras tem a string
print(len(minha_string))
#escolher uma letra especifica do texto
print(minha_string[14])
#achar o index(numero) de uma letra/fragmento do texto
print(minha_string.index("texto"))
print(minha_string.index("t"))
#verificarse o texto está na string
x = "texto" in minha_string
y = "eu" in minha_string
print(x)
print(y)
#colocar varias linha
nova_string = """linha1,
linha2, 
linha3."""
new_string = "linha1,\nlinha2,\nlinha3."
print(nova_string)
print(new_string)
#imprimir aspas
texto = "\"bom\""
print(texto)
#verificação de texto
print(minha_string.isspace())
print(minha_string.isnumeric())
print(minha_string.isalpha())
print(minha_string.isalnum())
print(minha_string.islower())
#contar a quantidade de letras
print(minha_string.count("e"))
#escrever cada palavra separadamente
minha_string.strip()
n = minha_string.split()
print(n[0])