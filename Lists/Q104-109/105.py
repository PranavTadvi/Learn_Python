a = [55, 66, 44, 33, 55, 88, 44]

old = int(input("Enter old num = "))
new = int(input("Enter new num = "))
print(a)
for i in range(0, len(a)):

    if a[i] == old:
        a[i] = new

print(a)
