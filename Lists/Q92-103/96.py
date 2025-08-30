my_list = [79, 54, 65, 23, 55, 75]
total = 0

# Iterae bt index
for i in range(0, len(my_list)):
    total = total + my_list[i]

print(total)

#  Iterate by value

for i in my_list:
    total = total + i

print(total)
