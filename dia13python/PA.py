termo = int(input("termo: "))
razão = int(input("razão: "))
for x in range(termo,termo+razão*10,razão):
    print(x, end=" -> ")
print("acabou")