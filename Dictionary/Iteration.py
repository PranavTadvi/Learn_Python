my_dict = {"name": "PT", "age": 24, "gender": "Male"}

marks = {"history": 56, "comp": 78, "maths": 59, "science": 89}

total = 0

for key in marks.keys():

    total = total + marks[key]

print(total)

print(len(marks))
