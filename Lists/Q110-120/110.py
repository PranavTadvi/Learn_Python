a = [12, 54, 85, 74, 54, 99, 85]


result=[]

for num in a:

    if num not in result:
        result.append(num)

print(result)