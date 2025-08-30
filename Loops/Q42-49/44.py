start = int(input("Enter start num ="))
end = int(input("Enter end num ="))
i=start
# while i<=end:
#     print(i, end=" ")
#     i=i+1

if start>end:
    print("Start should be smaller")

while i<=end:
    print(i, end=" ")
    i=i+1