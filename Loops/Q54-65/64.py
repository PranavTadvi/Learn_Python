num = int(input("Enter num ="))

fact=1
for i in range(1,num+1):
        print(i,end=" ")
        fact=fact*i
print("\n")
print(f"Factorial of {num} = {fact}")