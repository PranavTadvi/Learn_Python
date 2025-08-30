a=[1,2,3,4,5,6,7,8,9,10]

odd=[]
even=[]

for i in a[:]:

    if i%2==0:
        even.append(i)
        a.remove(i)
    elif i%2 !=0:
        odd.append(i)
        a.remove(i)
    else:
        print("Done")


print(f"Odd = {odd}")
print(f"Even = {even}")
print(a)


