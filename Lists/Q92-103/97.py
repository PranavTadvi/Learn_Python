my_list = [79, 54, 65, 23, 55, 75,56]

count = 0

# for i in my_list:

#     if i % 2 == 0:
#         print(i,end=" ")
#         count = count + 1

for i in range(0,len(my_list)):

    if my_list[i] % 2 == 0:
        print(my_list[i],end=" ")
        count = count + 1

print()

print(f"Even no is {count}")
