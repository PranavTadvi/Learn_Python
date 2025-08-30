a = [84, 75, 99, 36, 55, 75, 99, 75]

a_cpy = []


for i in range(0, len(a)):
    if i not in a:
        a_cpy.append(a[i])

print(a_cpy, end=" ")

highest_occ_element = 0
highest_occurence = 0

for num in a_cpy:
    c = a.count(num)
    print(f"{num} occurs {c} times")

    if c > highest_occurence:
        highest_occurence = c
        highest_occ_element = num

print(f"Highest occured num is = {highest_occ_element}")
