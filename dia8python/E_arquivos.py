#principal função("caminho","maneira que vai abrir o arquivo")

#r=read/leitura; a=append/incrementar; w=write/escrever; x=criar arquivo; r+=ler e escrever

arquivo = open("TesteComArquivos/test.txt","r")

print(arquivo.readable())
print(arquivo.read())

arquivo.close()
##########################################################################################################
arquivo = open("TesteComArquivos/test.txt","r")

print(arquivo.readline())
print(arquivo.readline())
print(arquivo.readline())

arquivo.close()
#########################################################################################################
arquivo = open("TesteComArquivos/test.txt","r")

lista = arquivo.readlines()
print(lista)
print(lista[0])

arquivo.close()
#########################################################################################################
arquivo = open("TesteComArquivos/test.txt","a")

arquivo.write("10\n")

arquivo.close()
#########################################################################################################
arquivo = open("TesteComArquivos/test.txt","w")

arquivo.write("234\n567\n890\n123\n456\n789")

arquivo.close()
########################################################################################################
import os

try:
    os.remove("TesteComArquivos/test2.txt")
except:
    print("arquivo não encontrado")
#só remove pastas vazias
try:
    os.rmdir("TesteComArquivos/pasta2")
except:
    print("pasta não encontrada")