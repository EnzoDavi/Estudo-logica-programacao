operation = int(input("operation:\n1-sum\n2-subtraction\n3-multiply\n4-division\n"))
N1 = float(input("first number: "))
N2 = float(input("second number: "))

match operation:
    case 1:
        result = N1 + N2
    case 2:
        result = N1 - N2
    case 3:
        result = N1 * N2
    case 4:
        result = N1 / N2

print(result)