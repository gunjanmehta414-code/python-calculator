name = input("Enter name: ")
m1 = float(input("Subject 1 Marks: "))
m2 = float(input("Subject 2 Marks: "))
m3 = float(input("Subject 3 Marks: "))

total = m1 + m2 + m3
perc = (total / 300) * 100

if perc >= 75: grade = "A"
elif perc >= 60: grade = "B"
elif perc >= 40: grade = "C"
else: grade = "F"

print(f"\n{name}\nTotal: {total}/300\nPercentage: {perc}%\nGrade: {grade}")