height = float(input("sua altura: "))
weight = float(input("seu peso: "))
bmi = height / weight ** 2

if bmi >= 25:
    print("obsese")
elif bmi < 25 and bmi >= 18:
    print("normal")
else:
    print("low weight")