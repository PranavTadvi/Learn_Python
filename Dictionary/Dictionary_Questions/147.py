# student_dict = {}
student_dict = {
    "S1": [55, 67, 76, 88, 75],
    "S2": [45, 65, 78, 98, 45],
    "S3": [54, 66, 79, 89, 70],
    "S4": [44, 65, 62, 53, 83],
}

# student_count = int(input("Enter num of students ="))

# for stu in range(0, student_count):
#     stu_marks = []
#     stu_name = input(f"Enter name of {stu+1} =")

#     for marks in range(1, 6):
#         m = int(input(f"Enter marks for sub {marks} ="))
#         stu_marks.append(m)

#     student_dict[stu_name] = stu_marks

for stu2, stu2_list in student_dict.items():

    sum = 0
    percentage = 0
    for marks2 in stu2_list:
        sum = sum + marks2
        percentage = sum * 100 / 500
    print(f"{stu2} = sum: {sum}, Percentage: {percentage:.2f}%")
