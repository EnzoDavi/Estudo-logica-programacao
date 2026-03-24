all = []
ages = []
while True:
    dic = {}
    dic["name"] = input("person's name: ")
    dic["age"] = ages.append(int(input("person's age: ")))
    dic["gender"] = str.upper(input("person's gender[M/F]: "))
    while dic["gender"] != "M" and dic["gender"] != "F":
        dic["gender"] = str.upper(input("please, write \"M\" or \"F\": "))
    all.append(dic)
    cont = str.upper(input("want to continue[Y/N]? "))
    while cont != "Y" and cont != "N":
        cont = str.upper(input("please, write \"Y\" or \"N\": "))
    if cont == "Y":
        dic.clear
    else:
        break
print("-="*20)
print(f"there is {len(all)} persons\nthe avarege age is: {sum(ages)/len(ages)}")
for x in range(0,len(all)):
    if ages[x] > sum(ages)/len(ages):
        print(f"{all[x]["name"]}({all[x]["gender"]}) is {ages[x]}, is older than the avarege")
print("the females are:")
for y in range(0,len(all)):
    if all[y]["gender"] == "F":
        print(f"{y}-{all[y]["name"]}")