new_str = str(input("Enter string="))
count = 0

# for ch in new_str:
#     if ch.isalpha():
#         count += 1

for ch in new_str:

    ascii = ord(ch)
    if (ascii >= 65 and ascii <= 90) or (ascii >= 97 and ascii <= 122):
        count += 1


print(count)
