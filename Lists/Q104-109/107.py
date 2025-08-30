a = [55, 55, 66, 33, 44, 88, 44, 25, 75]


for i in a[:]:
    if i % 5 == 0:
        print(i, end=" ")
        a.remove(i)


print()
print(a)
