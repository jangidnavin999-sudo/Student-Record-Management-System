# Set Operations

# Create sets
departments = {"AIML", "CSE", "IT", "ENTC"}
subjects = {"Python", "Maths", "Physics", "Python"}
clubs = {"Coding", "Sports", "Music"}

print("Departments:", departments)
print("Subjects:", subjects)
print("Clubs:", clubs)

# Add an element
departments.add("Mechanical")
print("\nAfter Adding Department:", departments)

# Remove an element
clubs.remove("Music")
print("After Removing Club:", clubs)

# Check an element
print("Is AIML available?", "AIML" in departments)

# Set operations
set1 = {"Python", "Maths", "Physics"}
set2 = {"Python", "Chemistry", "Maths"}

print("\nUnion:", set1.union(set2))
print("Intersection:", set1.intersection(set2))
print("Difference:", set1.difference(set2))

print("Total Departments:", len(departments))