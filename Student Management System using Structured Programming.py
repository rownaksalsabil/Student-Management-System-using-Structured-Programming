class Student:
    def __init__(self, roll, name, age):
        self.roll = roll
        self.name = name
        self.age = age

def display_students(lst):
    for s in lst:
        print(f"{s.roll} {s.name} {s.age}")

# i) Insert students
students = []
N = int(input("Enter number of students: "))
for i in range(N):
    roll = int(input("Roll No: "))
    name = input("Name: ")
    age = int(input("Age: "))
    students.append(Student(roll, name, age))

# ii) Separate odd/even
odd_students = [s for s in students if s.roll % 2 != 0]
even_students = [s for s in students if s.roll % 2 == 0]

# iii) Sort
odd_students.sort(key=lambda s: s.roll)
even_students.sort(key=lambda s: s.roll)

print("Odd Roll No Students:")
display_students(odd_students)
print("Even Roll No Students:")
display_students(even_students)

# iv) Swap at K and K+2
K = int(input("Enter K: "))
if 0 <= K < len(students) - 2:
    students[K], students[K+2] = students[K+2], students[K]

# v) Write to file
with open("students.txt", "w") as f:
    for s in students:
        f.write(f"{s.roll} {s.name} {s.age}\n")

# vi) Delete K-1
if 0 <= K-1 < len(students):
    del students[K-1]

# vii) Write updated list
with open("students.txt", "w") as f:
    for s in students:
        f.write(f"{s.roll} {s.name} {s.age}\n")
