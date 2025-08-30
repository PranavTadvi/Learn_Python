i=1
count=0
while i<=100:
    print(i)
    if i%7 == 0:
        count=count+1
    i=i+1

print(f"Total Nums divisible by 7 between 1 to 100 = {count}")