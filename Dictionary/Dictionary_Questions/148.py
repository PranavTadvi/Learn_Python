student_marks = {
    "English": 85,
    "Mathematics": 92,
    "Science": 88,
    "History": 76,
    "Computer": 95,
}

sub_name = input("Enter sub name =")
Exist = False

for subs in student_marks:

    if sub_name == subs:
        print(student_marks[sub_name])
        Exist = True
        break

if not Exist:
    print("Invalid")
