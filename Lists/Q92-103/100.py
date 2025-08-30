my_list = [79, 54, 65, 23, 55, 75, 99, 102, 105, 100, 120]

total = 0

for i in range(0, len(my_list)):

    if my_list[i] % 3 == 0 or my_list[i] % 4 == 0:
        print(my_list[i], end=" ")
        total = total + my_list[i]
print()
print(f"Sum of all nums divide by 3 and 4 is = {total}")
