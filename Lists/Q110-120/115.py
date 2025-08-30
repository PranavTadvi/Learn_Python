a = [84, 75, 99, 36, 55, 74, 99, 74]
a2 = [84, 75, 99, 36, 55, 74, 98, 76]

result = []

# for num in range(0, len(a)):

#     for num2 in range(0, len(a2)):

#         if a[num] == a2[num2] and result.count(a[num]) != 1:
#             result.append(a[num])

for num in a:
    if num in a2:
        if num not in result:
            result.append(num)

print(result, end=" ")
