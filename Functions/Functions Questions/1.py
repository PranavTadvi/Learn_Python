def rev(mstring):

    newStr = ""

    for i in range(len(mstring) - 1, -1, -1):
        print(mstring[i])
        newStr = newStr + mstring[i]

    return newStr


res = rev("Hello")
print(res)
