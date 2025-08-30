Odd = [1, 3, 5, 7, 9]
Even = [2, 4, 6, 8, 10]
a = []
a2 = Odd + Even

for odd in Odd:
    a.append(odd)

for even in Even:
    a.append(even)

temp = 0

for i in range(0, len(a)):

    for j in range(0, len(a) - i - 1):
        if a[j] > a[j + 1]:

            temp = a[j + 1]
            a[j + 1] = a[j]
            a[j] = temp

print(a)
