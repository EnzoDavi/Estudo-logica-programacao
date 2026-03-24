def texto(mensage):
    print("-="*20)
    print(" "*((40-len(mensage))//2),end= f"{mensage}\n")
    print("-="*20)
texto("hi")
texto("how are you?")
texto("what is the meaning of the life")