my_str = "Hello World"


words = my_str.split()
reversed_words = []

for i in range(0, len(words)):
    word = words[i]
    reversed_word = ""

    for j in range(0, len(word)):
        ch = word[j]

        reversed_word = ch + reversed_word

    reversed_words.append(reversed_word)

res = " ".join(reversed_words)

print(res)
