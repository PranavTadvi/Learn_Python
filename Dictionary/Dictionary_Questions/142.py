marks = {}

subject_count = int(input("Enter how many subjects ="))
for num in range(0, subject_count):

    subject_name = input("Enter subject name =")
    subject_marks = int(input(f"Enter subject marks for {subject_name} ="))

    marks[subject_name] = subject_marks

print(marks)
