students_data = {
    "anirudh": {
        "roll_number": 101,
        "gender": "Male",
        "marks": [78, 89, 67, 92, 54],
    },
    "sara": {
        "roll_number": 202,
        "gender": "Female",
        "marks": [90, 75, 82, 68, 91],
    },
    "alex": {
        "roll_number": 303,
        "gender": "Female",
        "marks": [82, 91, 56, 78, 69],
    },
}


# for name, details in students_data.items():
#     total = 0
#     for marks in details["marks"]:
#         total = total + marks

#     print()
#     print(f"{name}->{total}", end=" ")

for name, details in students_data.items():
    total = sum(details["marks"])
    print(f"{name}->{total}", end="\n")

# print(students_data["alex"]["marks"])
# total = 0
# for val in students_data["alex"]["marks"]:
#     total = total + val
#     print(val, end=" ")

# print()
# print(total)
