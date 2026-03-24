grades = []
names = []
number = 0

for x in range(5):
    student = input("student: ")
    grade = float(input("grade: "))
    names.append(student)
    grades.append(grade)

mean = sum(grades)/len(grades)
print("students' count: ", len(names))
print("mean: ", mean)

for y in range(5):
    print(names[number], ": ", grades[number])
    number = number + 1

