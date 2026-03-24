def cont(start,end,sum):
    for x in range(start,end,sum):
        print(x,end=" ")
    print("\n")
cont(1,11,1)
cont(2,11,2)
cont(int(input("start: ")),int(input("end: ")),int(input("sum: ")))