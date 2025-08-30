my_list = [79, 54, 65, 23, 55, 75, 99, 102, 105, 100, 120]

smallest = my_list[0]

for i in range(0, len(my_list)):

    if my_list[i] < smallest:
        smallest = my_list[i]

print(smallest)
