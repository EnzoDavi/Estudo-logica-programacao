#lista sem ordem especifica
frutas = {"banana", "abacaxi", "maça", "maça"}

frutas.add("pera")
frutas.remove("abacaxi")
#vai remover o ultimo valor d lista, porem por não ter uma ordem especifica vai remover um aleatorio
frutas.pop()

print(frutas)
##########################################################################################################
set1 = {"eu","vc","nós"}
set2 = {2,2.1,365}
set3 = {True,False}

print(set1, set2, set3)
###########################################################################################################

#dicionario
dias = {
    "01" : "JAN",
    "02" : "FEV",
    "03" : "MAR",
    "04" : "ABR",
    "05" : "MAI",
    "06" : "JUN",
    "07" : "JUL",
    "08" : "AGO",
    "09" : "SET",
    "10" : "OUT",
    "11" : "NOV",
    "12" : "DEC"
}

print(dias)
print(dias["07"],dias["01"],dias["12"])
print(dias.get("11"),dias.get("13"))
print(len(dias))