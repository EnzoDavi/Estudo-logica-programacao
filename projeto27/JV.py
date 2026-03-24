import random as rd

j = 0
r = 0
f = 0
o = []
m = [["-","-","-"],
     ["-","-","-"],
     ["-","-","-"]]  

def verificar(s):
    for i in m:
        if i[0] == i[1] == i[2] == s:
            return True

    for i in range(3):
        if m[0][i] == m[1][i] == m[2][i] == s:
            return True

    if m[0][0] == m[1][1] == m[2][2] == s:
        return True
    if m[0][2] == m[1][1] == m[2][0] == s:
        return True

def acao():
    print("  1 2 3")
    for i in range(3):
        print(f"{i + 1} {m[i][0]} {m[i][1]} {m[i][2]}")
    while True:
        a = input("seu movimento (l/c): ").split("/")
        if a not in o:
            m[int(a[0])-1][int(a[1])-1] = "x"
            o.append(a)
            break
        else:
            print("casa ocupada")
    if len(o) != 8:
        while True:
            a = [str(rd.randint(1,3)),str(rd.randint(1,3))]
            if a not in o:
                m[int(a[0])-1][int(a[1])-1] = "o"
                o.append(a)
                break

while True:
    acao()
    if verificar("x"):
        j += 1
        print("  1 2 3")
        for i in range(3):
            print(f"{i + 1} {m[i][0]} {m[i][1]} {m[i][2]}")
        o = []
        m = [["-","-","-"],
            ["-","-","-"],
            ["-","-","-"]]
        print(f"jogador: {j}\nrobô: {r}")
        if input("deseja continuar: ") == "n":
            break
    if verificar("o"):
        r += 1
        print("  1 2 3")
        for i in range(3):
            print(f"{i + 1} {m[i][0]} {m[i][1]} {m[i][2]}")
        o = []
        m = [["-","-","-"],
            ["-","-","-"],
            ["-","-","-"]]
        print(f"jogador: {j}\nrobô: {r}")
        if input("deseja continuar: ") == "n":
            break