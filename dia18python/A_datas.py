def menu(a):
    print("-="*20 + "\n             MENU PRINCIPAL\n" + "-="*20 + "\n \033[33m 1 \033[34m - ver pessoas cadastradas\n \033[33m 2 \033[34m - cadastrar nova pessoas\n \033[33m 3 \033[34m - sair do programa \033[0m \n" + "-="*20)
    pergunta(1)

def pergunta(opção):
    try:
        opção = int(input("\033[35m Que opção deseja? \033[36m"))
        print("\033[0m-="*20)
        if opção in range(1,4):
            match opção:
                case 1:
                    banco = open("banco.txt","r")
                    print(banco.read())
                    banco.close()
                    menu(1)
                case 2:
                    banco1 = open("banco.txt","a")
                    banco1.write(input("new person: ") + ", ")
                    banco1.close()
                    menu(1)
                case 3:
                    print("-="*20 + "\n      THANK YOU FOR USE THE PROGRAM\n" + "-="*20)
        else:
            print("\033[31messe não é um valor valido\033[0m")
            menu(1)
    except:
        print("\033[31messe não é um valor valido\033[0m")
        menu(1)
    

menu(1)