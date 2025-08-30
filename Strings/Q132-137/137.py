my_str = str(input("Enter string ="))

char_count = 0
num_count = 0
sym_count = 0

for ch in range(0, len(my_str)):

    if my_str[ch].isalpha():
        char_count = char_count + 1
    elif my_str[ch].isnumeric():
        num_count = num_count + 1
    else:
        sym_count = sym_count + 1

print(
    f"Char count = {char_count} \n Num count = {num_count} \n Sym count = {sym_count}"
)
