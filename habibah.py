# dictionary 

student={"name":"safa", "ID": 100, "Course":"CyberSecurity"}
print("student name is",student["name"])
print("student ID is",student["ID"])
print("student course is",student["Course"])
# to change the value
student["ID"]=200
print("student ID is",student["ID"])
print("..............")

for k,v in student.items():
    print(f"key:{k}")
    print(f"value:{v}")

#for k,v in student.items():
#    print(f"key:{k}:{v}")

print("..............")

student = {'name': 'safa', 'ID': 200, 'course': 'CyberSecurity'}
print('Before deleting:', student)
del student['course']
print('After deleting:', student)

student["level"]="4"
print("after adding level:", student)

student={"name":"safa", "ID": 100, "Course":"CyberSecurity", "marks": [90, 80, 70]}
print(student["marks"])
print(student["marks"][0])



# create 3 dictionaries 

student1 = {"name": "safa", 
            "ID": 100, 
            "Course": "CyberSecurity",
            "marks": [90, 80, 70]}

student2 = {"name": "alpha",
            "ID": 200, 
            "Course": "CyberSecurity",
            "marks": [85, 75, 65]}

student3 = {"name": "ameena",
            "ID": 300,
            "Course": "CyberSecurity",
            "marks": [95, 85, 75]}

print([student1, student2, student3])


print("..............")

print("Student 1:", student1)
print("Student 2:", student2)
print("Student 3:", student3)

print("..............")

print(student[0])

# create ask user to enter number of students in the class. 
# crate 2 dictionaries . for each dictionary ask user to enter their name id course and marks.during execution
# work with list 
# also work with update() function .
# dict 


print(input("Enter the number of students in the class: "))
print(input("Enter 1st student name: "))
print(input("Enter 1st student ID: "))
print(input("Enter 1st student Course: "))
print(input("Enter 1st student marks: "))


