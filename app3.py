from models.classroom import classroom
from models.student import Student

oop = classroom("OOP")
oop.add_student(Student(1, "Alice", 20, "S001"))
oop.add_student(Student(2, "Bob", 22, "S002"))
print(f"จำนวนนักเรียนในห้อง {len(oop)}")
oop.add_student(Student(3, "Charlie", 21, "S003"))
print(len(oop))
print("Students in OOP classroom:")
for i in range(len(oop)):
    print(oop[i])