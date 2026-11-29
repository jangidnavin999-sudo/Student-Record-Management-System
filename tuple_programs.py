# Tuple Operations

# Student details stored in a tuple
student = (101, "Rahul Sharma", "AIML", "15-05-2006")

print("Student Tuple:", student)

# Access tuple elements
print("Roll Number:", student[0])
print("Student Name:", student[1])
print("Department:", student[2])
print("Date of Birth:", student[3])

# Tuple length
print("Total Elements:", len(student))

# Check element
print("Is AIML present?", "AIML" in student)

# Tuple slicing
print("First Three Elements:", student[:3])