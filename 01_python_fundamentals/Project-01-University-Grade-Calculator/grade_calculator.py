# 1. Ask for the student's name
name = input("Enter student's name: ")

# 2 & 3. Ask for obtained and total marks
obtained = float(input("Enter marks obtained: "))
total = float(input("Enter total marks: "))

# 4. Check if the marks are valid
if total <= 0:
    print("Error: Total marks must be greater than zero.")
elif obtained < 0:
    print("Error: Marks cannot be negative.")
elif obtained > total:
    print("Error: Obtained marks cannot exceed total marks.")
else:
    # 5. Calculate the percentage
    percentage = (obtained / total) * 100

    # 6. Assign a grade (indented inside 'else')
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    # 7. Display the complete result (indented inside 'else')
    print("\n--- Student Result ---")
    print("Name:", name)
    print("Obtained Marks:", obtained)
    print("Total Marks:", total)
    print("Percentage:", round(percentage, 2), "%")
    print("Grade:", grade)