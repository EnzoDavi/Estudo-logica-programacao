try:
    numero = int(input("digite um numero: "))
    print(numero)
    print(10/numero)
except ZeroDivisionError:
    print("não é possivel dividir por zero")
except ValueError:
    print("esse não é um valor valido")
except:
    print("erro desconhecido")
finally:
    print("finalizado")