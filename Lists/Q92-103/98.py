my_list = [79, 54, 65, 23, 55, 75, 99, 102, 105, 100, 120]
count = 0


# for i in my_list:

#     if i%2==0 and i%5==0:
#         print(i,end=" ")
#         count=count+1


for i in range(0, len(my_list)):

    if my_list[i] % 2 == 0 and my_list[i] % 5 == 0:
        print(my_list[i], end=" ")
        count = count + 1

print()
print(f"Total Nums divide by 2 and 5 are = {count} ")
