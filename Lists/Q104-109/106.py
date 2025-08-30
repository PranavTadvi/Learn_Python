a = [55, 66, 44, 33, 55, 88, 44]

new_list = []

print(a)

for i in a[:]:

    if i % 2 != 0:
        a.remove(i)
      
# print(new_list)
print(a)


# for i in a:

#     if i % 2 != 0:
#         # new_list.append(i)
#         a.remove(i)

