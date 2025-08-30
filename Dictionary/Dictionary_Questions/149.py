student_dict = {
    "S1": [55, 67, 76, 88, 75],
    "S2": [45, 65, 78, 98, 45],
    "S3": [54, 66, 79, 89, 70],
    "S4": [44, 65, 62, 53, 83],
}


highest_marks = 0
stu_name = ""

for name, marks in student_dict.items():
    total = sum(marks)

    if total > highest_marks:
        highest_marks = total
        stu_name = name

print(f"{stu_name} has highest marks = {highest_marks}")
