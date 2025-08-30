my_str = input("Enter a string =")


freq = {}

for ch in my_str:

    if ch in freq:
        freq[ch] = freq[ch] + 1
    else:
        freq[ch] = 1


print(freq)
