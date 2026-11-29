# List Operations

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    students.append(name)

print("\nStudent List:", students)
print("Total Students:", len(students))

students.sort()
print("Sorted List:", students)

search = input("\nEnter name to search: ")

if search in students:
    print(search, "found in the list")
else:
    print(search, "not found in the list")

students.append("New Student")
print("After Adding:", students)

students.pop()
print("After Removing Last Student:", students)