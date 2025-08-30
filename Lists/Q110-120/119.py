a = [84, 75, 99, 36, 55, 74, 85, 99, 74, 29]

first = []
second = []

for i in range(0, len(a)):

    if i < len(a) / 2:
        first.append(a[i])
    else:
        second.append(a[i])


print(first, end=" ")
print()
print(second, end=" ")
