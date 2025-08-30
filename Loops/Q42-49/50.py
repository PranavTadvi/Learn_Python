i=1
count =0

while i<=200:
    if i%6==0 and i%7==0:
        print(i)
        count=count+1
    i=i+1

print(f"Total Nums divisible by 6 and  7 between 1 to 200 = {count}")