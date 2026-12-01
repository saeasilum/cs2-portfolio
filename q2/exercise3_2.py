# Problem 2: Classroom Attendance Counter
# This program prints numbered student attendance and summarizes present, absent, and total counts.

print("Classroom Attendance Counter")

# 1. Store initial attendance records in a list
attendance = [
    "Present", "Absent", "Present",
    "Present", "Absent", "Present"
]

# 2. Display each record numbered from Student 1 onward
for i in range(len(attendance)):
    print(f"Student {i + 1}: {attendance[i]}")

# 3, 4 & 5. Count present, absent, and total students using built-in methods/functions
present_count = attendance.count("Present")
absent_count = attendance.count("Absent")
total_students = len(attendance)

# 6. Display the attendance summary
print()
print("Attendance Summary")
print(f"Total Students: {total_students}")
print(f"Present: {present_count}")
print(f"Absent: {absent_count}")
