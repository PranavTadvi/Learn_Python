my_list = [55, 56, 76, 87, 67, 43, 44]

# Iteration by value
for i in my_list:
    if i%2 == 0:
        print(i,end=" ")

print()
# Iteration bt index

for i in range(0, len(my_list)):
    if my_list[i] % 2 == 0:
        print(my_list[i], end=" ")
