a = [84, 75, 99, 36, 55, 74, 85,  99, 74]
largest = float("-inf")
second_largest = float("-inf")

for num in range(0, len(a)):

    if a[num] > largest:
        second_largest = largest
        largest = a[num]
    elif a[num] > second_largest and a[num] < largest:
        second_largest = a[num]

print(second_largest)
