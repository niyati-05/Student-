import sys

# Check command-line arguments
if len(sys.argv) == 7:
    script_name = sys.argv[0]
    name = sys.argv[1]
    department = sys.argv[2]
    semester = sys.argv[3]
    m1 = sys.argv[4]
    m2 = sys.argv[5]
    m3 = sys.argv[6]
else:
    script_name = sys.argv[0]
    name = "Niyati Gogri"
    department = "BCA"
    semester = "3"
    m1 = "98"
    m2 = "96"
    m3 = "89"

# Calculate total and average
total_marks = int(m1) + int(m2) + int(m3)
average_marks = total_marks / 3

# Display details
print("Script Name:", script_name)
print("Student Name:", name)
print("Department:", department)
print("Semester:", semester)
print("Marks in 3 Subjects:", m1, m2, m3)
print("Total Marks:", total_marks)
print("Average Marks:", average_marks)

# Grade calculation
if average_marks >= 90:
    grade = "A"
elif average_marks >= 80:
    grade = "B"
elif average_marks >= 70:
    grade = "C"
elif average_marks >= 60:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)