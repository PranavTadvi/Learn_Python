my_list = [79, 54, 65, 23, 55, 75, 99, 102, 105, 100, 120]

largest = my_list[0]

# for i in my_list:

#     if largest < i:
#         largest = i
#         print(largest, end=" ")


for i in range(0, len(my_list)):
    if my_list[i] > largest:
        largest = my_list[i]


print(largest)
