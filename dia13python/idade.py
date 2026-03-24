maior = 0
menor = 0
for x in range(1,8):
    pessoa = int(input(f"nacimento da {x}° pessoa"))
    if 2024-pessoa >= 18:
        maior+=1
    else:
        menor+=1

print(f"há {maior} pessoas de maior e {menor} pessoas de menor")