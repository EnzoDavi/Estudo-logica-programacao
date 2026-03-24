def geral(valor,aumento,diminuição):
    while True:
        valor = input("numero ")
        try:
            valor = str(valor).replace(",",".",1)
            valor = float(valor)
            break
        except:
            print("\033[91m esse não é um valor valida \033[0m")
    print("-="*20 + "\n            ANALISE DO PREÇO\n" + "-="*20 + f"\nvalor: {valor}\ndobro: {valor*2}\nmetade: {valor/2}\n{aumento}% de aumento: {valor*(1+(aumento/100))}\n{diminuição}% de redução: {valor - (valor*(diminuição/100))}")