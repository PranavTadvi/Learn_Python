my_str = str(input("Enter string ="))


# new_str = my_str.upper()

# print(new_str)

new_str = ""

for ch in range(0, len(my_str)):
    ascii = ord(my_str[ch])

    if ascii >= 97 and ascii <= 122:

        new_ascii = ascii - 32

        char = chr(new_ascii)

        new_str = new_str + char
    else:
        new_str = new_str + ch

print(new_str)
