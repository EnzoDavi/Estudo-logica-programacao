def my_fuction(value1, value2, value3):
    return (value1 + value2)/value3

while True:
    value1 = int(input("value1: "))
    value2 = int(input("value2: "))
    value3 = int(input("value3: "))
    answer = my_fuction(value1, value2, value3)
    print(value1, "+", value2, "/", value3, "=", answer)