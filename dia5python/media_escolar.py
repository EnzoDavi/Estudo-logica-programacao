grades = []
while True:
    text = input("grade: ")
    if text == "end":
        break
    else:
        grades.append(float(text))

print((sum(grades))/(len(grades)))