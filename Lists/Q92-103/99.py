my_list = [79, 54, 65, 23, 55, 75, 34, 56]

total = 0

# for i in my_list:

#     if i % 2 == 0:
#         total = total + i
#         print(i, end=" ")

for i in range(1, len(my_list)):

    if my_list[i] % 2 == 0:
        total = total + my_list[i]
        print(my_list[i], end=" ")
print()
print(f"Total of all even nums in list is ={total}")
