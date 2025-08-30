list1 = [1, 2, 3, 4, 5, 6]
list2 = [4, 5, 6, 7, 8, 9]

a = set(list1)
b = set(list2)

new_list = list(a.intersection(b))
print(new_list)

print(a & b)
print(a | b)
