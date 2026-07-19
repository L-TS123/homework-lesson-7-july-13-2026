# START
num_students = int(input("Enter number of students"))
i = 0
min_grade = 100
while i < num_students and min_grade != 0:
    grade = int(input("Enter grade"))
    i = i + 1
    if grade < min_grade:
        min_grade = grade
print(min_grade)
# STOP