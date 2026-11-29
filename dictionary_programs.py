# Dictionary Operations

# Create student dictionary
student = {
    "roll_number": 101,
    "name": "Rahul Sharma",
    "department": "AIML",
    "subjects": ["Python", "Maths", "Physics"],
    "marks": [85, 90, 78],
    "attendance": 90,
    "email": "rahul@example.com"
}

# Display student details
print("Student Details:")
for key, value in student.items():
    print(key, ":", value)

# Access dictionary values
print("\nStudent Name:", student["name"])
print("Department:", student["department"])

# Add new information
student["club"] = "Coding"
print("\nAfter Adding Club:", student)

# Update information
student["attendance"] = 95
print("\nUpdated Attendance:", student["attendance"])

# Calculate average marks
average = sum(student["marks"]) / len(student["marks"])
print("Average Marks:", average)

# Remove an element
student.pop("club")
print("\nAfter Removing Club:", student)

# Total dictionary entries
print("Total Entries:", len(student))