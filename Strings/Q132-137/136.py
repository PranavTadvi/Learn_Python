my_str = str(input("Enter string="))

count = 0

for ch in range(0, len(my_str)):

    if my_str[ch] == " ":
        count = count + 1
print(count)
