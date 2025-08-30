inp = str(input("Enter string ="))

new_str = ""

# for ch in range(0, len(inp)):

#     ascii = ord(inp[ch])

#     if ascii >= 65 and ascii <= 90:

#         new_ascii = ascii + 32

#         char = chr(new_ascii)

#         new_str = new_str + char
#     elif ascii >= 97 and ascii <= 122:

#         new_ascii = ascii - 32

#         char = chr(new_ascii)

#         new_str = new_str + char
#     else:
#         new_str = new_str + ch

for ch in range(0, len(inp)):

    if inp[ch].islower():

        char = inp[ch].upper()

        new_str = new_str + char
    elif inp[ch].isupper():
        char = inp[ch].lower()

        new_str = new_str + char
    else:
        new_str = new_str + ch

print(new_str)
