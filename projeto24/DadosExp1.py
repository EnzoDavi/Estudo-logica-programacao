import matplotlib.pyplot as plt
import numpy as np
import random as rd

#variaveis globais
N_dadosI = 100
N_lados = 6
x = np.linspace(0,30,100)

#gráfico teorico
ax = plt.subplot()
ax.plot(x,N_dadosI*((N_lados-1)/N_lados)**x) #a função é dada semelhante ao decaimento radioativo com o numero inicial sendo multiplicado pelo numero
# de particulas que "sobram" elevado pelo tempo(no caso, numero de rodadas)
#plt.show()

#grafico real
#lista que seram usadas como paramentros x e y do gráfico
valores_dados = []
N_rodadas = []
#adcionar os valores a lista
while N_dadosI > 0:
#adicionados valores de x
    if len(N_rodadas) == 0:
        N_rodadas.append(0)
    else:
        N_rodadas.append(N_rodadas[-1]+1)
#adicionando valores de y
    valores_rodados = []
    for i in range(0,N_dadosI+1):
        valores_rodados.append(rd.randint(1,N_lados))
    valores_dados.append(N_dadosI)
    N_dadosI = N_dadosI - valores_rodados.count(1)
#mostrando o grafico
print(valores_dados)
ax2 = plt.subplot()
ax2.plot(N_rodadas,valores_dados)
plt.show()
