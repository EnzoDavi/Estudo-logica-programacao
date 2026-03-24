class carro:
    def __init__(self,marca,modelo,cor,combustivel):
        self.marca = marca
        self.modelo = modelo
        self.cor = cor
        self.combustivel = combustivel
        self.ligado = False
        self.velocidade = 0
    
    def ligar(self):
        if self.ligado:
            self.ligado = True
        else:
            print("carro ligado")
            self.ligado = True
    def desligar(self):
        if self.ligado == False:
            self.ligado = False
        else:
            print("carro desligado")
            self.ligado = False
    def acelerar(self):
        if self.ligado == True and self.combustivel > 0:
            print(f"{self.velocidade}Km/h")
            print(f"{self.combustivel}L")
            self.velocidade += 1
            self.combustivel -= 1
        elif self.ligado == True and self.combustivel <= 0:
            print("carro sem gasolina")
        else:
            print("carro desligado")