my_str = str(input("Enter string ="))

uppercase_count = 0
lowercase_count = 0


# for ch in range(0, len(my_str)):

#     if my_str[ch].isupper():
#         uppercase_count = uppercase_count + 1
#     elif my_str[ch].islower():
#         lowercase_count = lowercase_count + 1
#     else:
#         print("Not a string")


for ch in range(0, len(my_str)):
    ascii = ord(my_str[ch])
    if ascii >= 65 and ascii <= 90:
        uppercase_count = uppercase_count + 1
    elif ascii >= 97 and ascii <= 122:
        lowercase_count = lowercase_count + 1

print(f"uppercase_count = {uppercase_count} and lowercase_count = {lowercase_count}")
