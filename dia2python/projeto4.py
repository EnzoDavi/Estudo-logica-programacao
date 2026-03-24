import os

message = []

name = input("nome: ")

while True:
    os.system('cls')

    if len(message) > 0:
        for m in message:
            print(m['name'], "-", m['text'])
    print("_____________________________")
    text = input("mensagem: ")
    if text == "fim":
        break
    message.append({
        "name": name,
        "text": text
    })