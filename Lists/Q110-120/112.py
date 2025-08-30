a = []


for i in range(0, 5):
    num = int(input(f"Enter nums at pos {i} ="))
    a.append(num)

print(a, end=" ")

result = []
for j in range(len(a) - 1, -1, -1):

    result.append(a[j])

print()
print(result)
