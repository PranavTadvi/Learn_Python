my_str = "helloWorldHowAreYou"

result = ""

for ch in range(0, len(my_str)):

    if my_str[ch].isupper():
        result = result + "-" + my_str[ch].lower()
    else:
        result = result + my_str[ch]


print(result, end=" ")
