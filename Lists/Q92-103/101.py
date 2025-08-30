my_list = [-5, 5, -4, 4, -6, 6, -7, 7]

positive = 0
negative = 0

# for i in my_list:

#     if i > 0:
#         print(i, end=" ")
#         positive = positive + 1
#     elif i < 0:
#         print(i, end=" ")
#         negative = negative + 1
#     else:
#         print("Zero")

for i in range(len(my_list)):

    if my_list[i] > 0:
        print(my_list[i], end=" ")
        positive = positive + 1
    elif my_list[i] < 0:
        print(my_list[i], end=" ")
        negative = negative + 1
    else:
        print("Zero")
print()
print(f"Total Positive nums are = {positive}")
print(f"Total Negative nums are = {negative}")
