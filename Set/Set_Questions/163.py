set1 = {1, 2, 3, 4, 5, 6}
set2 = {4, 5, 6, 7, 8, 9}


res = set1.intersection(set2)

if len(res) == 0:
    print("Both sets have nothing in common")
else:
    print("Both sets have somthing in common")
