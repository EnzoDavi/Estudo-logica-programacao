float(input("number 1: "))
N2 = float(input("number 2: "))
while True:
    operation = int(input("add[1]\nmultiplication[2]\nthe greatest[3]\nchoose another number[4]\nstop the programing[5]\n"))
    if operation > 5:
        print("valor invalido")
    else:
        match operation:
            case 1:
                print(f"{N1} + {N2} = {N1+N2}\n================================================================================")
            case 2:
                print(f"{N1} * {N2} = {N1*N2}\n================================================================================")
            case 3:
                if N1 > N2:
                    print(f"{N1} is greater\n================================================================================")
                if N1 < N2:
                    print(f"{N2} is greater\n================================================================================")
                else:
                    print("the values is equal\n================================================================================")
            case 4:
                N1 = float(input("number 1: "))
                N2 = float(input("number 2: "))
                print("================================================================================")
            case 5:
                print("right, thx for use :)")
                break