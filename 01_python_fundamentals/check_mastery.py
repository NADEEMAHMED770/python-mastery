name = input("Enter your name: ")
age = int(input("Enter your age: "))
semester = int(input("Enter your semester: "))
cgpa = float(input("Enter your CGPA: "))
enrollment_status = bool(input("Are you enrolled? (True/False): "))

if age >= 30:
    print("You are too old to be a student.")
elif age <= 15:
    print("You are too small to be a student.")
else:
    print("You are eligible to be a student.")

if semester < 1 or semester > 8:
    print("Invalid semester. Please enter a value between 1 and 8.")
else:
    print("You are in semester", semester)

if cgpa < 0.0 or cgpa > 4.0:
    print("Invalid CGPA. Please enter a value between 0.0 and 4.0.")
else:
    print("Your CGPA is", cgpa)

print("="*5+"Student Academic Profile"+"="*5)
print("Name:", name)
print("Age:", age)
print("Semester:", semester)
print("CGPA:", cgpa)
print("Enrollment Status:", enrollment_status)

print("="*5+"Data Types"+"="*5)
print("Name:", type(name))
print("Age:", type(age))
print("Semester:", type(semester))
print("CGPA:", type(cgpa))
print("Enrollment Status:", type(enrollment_status))