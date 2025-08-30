a = [12, 54, 85, 74, 54, 99, 85]

num = int(input("Enter num ="))

if num in a:
    index=a.index(num)
    print(f"Index = {index}")
else:
    print(-1)