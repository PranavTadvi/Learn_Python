a = [84, 75, 99, 36, 55]

total = 0

# for i in a:
#     total = total + i

for i in range(0, len(a)):

    total = total + a[i]

avg = total / len(a)

print(avg)
