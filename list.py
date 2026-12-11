snacks=["mars","lays","oreo"]
for i in snacks: 
    print("the",snacks.index(i)+1,"element is",i)

print("Enter details for student 1: ")

student1 = {
    "name": input("Enter student name: "),
    "id": input("Enter student ID: "),
    "course": input("Enter course name: "),
    "marks": [
    float(input("Enter marks for subject 1: ")),
    float(input("Enter marks for subject 2: ")),
    float(input("Enter marks for subject 3: "))
]
}

print("\nEnter details for student 2: ")

student2 = {
    "name": input("Enter student name: "),
    "id": input("Enter student ID: "),
    "course": input("Enter course name: "),
    "marks": [
    float(input("Enter marks for subject 1: ")),
    float(input("Enter marks for subject 2: ")),
    float(input("Enter marks for subject 3: "))
]
}

students = [student1, student2]

print("\n===== STUDENT INFORMATION =====\n")

for student in students:
    print(f"Name: {student['name']}")
    print(f"ID: {student['id']}")
    print(f"Course: {student['course']}")
    print(f"Marks: {student['marks']}")
    print()

