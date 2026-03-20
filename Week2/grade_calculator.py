def calculate_grade(marks):
    if marks >= 90:
        return "A", "Excellent! Keep it up!"
    elif marks >= 80:
        return "B", "Very Good! Keep going!"
    elif marks >= 70:
        return "C", "Good effort!"
    elif marks >= 60:
        return "D", "You can improve!"
    else:
        return "F", "Don't give up! Try again!"

# Input
name = input("Enter student name: ")
marks = int(input("Enter marks (0-100): "))

# Validation
while marks < 0 or marks > 100:
    print("Invalid marks! Enter between 0 and 100.")
    marks = int(input("Enter marks again: "))

# Calculate grade
grade, message = calculate_grade(marks)

# Output
print("\nRESULT")
print("Name:", name)
print("Marks:", marks)
print("Grade:", grade)
print("Message:", message)