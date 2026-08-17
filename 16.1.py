# Student Marks Analysis
print("----- Student Marks Report -----")
print("")
marks = [11,68,82,79,28,22,89,57,82,97,57,32,100,68,77,99,90,33,99,76]

# Search a mark (Optional)
search = int(input("Enter a mark to search: "))
if search in marks:
    print(search, "is present in the list.")
else:
    print(search, "is not present in the list.")
print("")

# Total Students
total_students = len(marks)
print("Total Students:", total_students)

# Highest, Lowest, Average
highest = max(marks)
print("Highest Marks:", highest)

lowest = min(marks)
print("Lowest Marks:", lowest)

average = sum(marks) / total_students
print("Average Marks:", round(average, 2))


# Passed and Failed
passed = 0
failed = 0

for mark in marks:
    if mark >= 40:
        passed += 1
    else:
        failed += 1
print("Passed:", passed)
print("Failed:", failed)

# Students scoring exactly 100
hundred = marks.count(100)
print("Students Scoring 100:", hundred)


# Pass Percentage
pass_percentage = (passed / total_students) * 100
print("Pass Percentage:", round(pass_percentage, 2), "%")

# Sorting
ascending = sorted(marks)
print("\nMarks in Ascending Order:", ascending)
descending = sorted(marks, reverse=True)
print("Marks in Descending Order:", descending)

# Second Highest and Second Lowest
second_highest = ascending[-2]
print("Second Highest Marks:", second_highest)
second_lowest = ascending[1]
print("Second Lowest Marks:", second_lowest)
print("")
# Check using all() and any()
all_passed = all(mark >= 40 for mark in marks)
print("Did all students pass?", all_passed)
any_failed = any(mark < 40 for mark in marks)
print("Did any student fail?", any_failed)
print("")

# Grade Distribution
print("Grade Distribution")
grade_A = 0
grade_B = 0
grade_C = 0
grade_D = 0
grade_E = 0
grade_F = 0
for mark in marks:
    if mark >= 90:
        grade_A += 1
    elif mark >= 80:
        grade_B += 1
    elif mark >= 70:
        grade_C += 1
    elif mark >= 60:
        grade_D += 1
    elif mark >= 40:
        grade_E += 1
    else:
        grade_F += 1
print("Grade A:", grade_A)
print("Grade B:", grade_B)
print("Grade C:", grade_C)
print("Grade D:", grade_D)
print("Grade E:", grade_E)
print("Grade F:", grade_F)