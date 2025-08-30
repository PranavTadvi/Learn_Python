my_list = []

for i in range(0, 5):
    num = int(input("Enter num="))

    my_list.append(num)

mul = 1

for j in range(0, len(my_list)):

    mul = mul * my_list[j]

print(mul)
