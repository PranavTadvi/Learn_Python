list1 = [1, 2, 3, 4, 5, 6]
list2 = [4, 5, 6, 7, 8, 9]
list3 = [4, 5, 6, 10, 11, 13, 14]


print(set(list1) & set(list2) & set(list3))
print(set(list1) | set(list2) | set(list3))
