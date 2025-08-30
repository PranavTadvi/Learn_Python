def countCh(mstring):

    my_dict = {"upper": 0, "lower": 0}

    for ch in range(0, len(mstring)):

        ascii = ord(mstring[ch])

        if ascii >= 65 and ascii <= 90:
            my_dict["upper"] = my_dict["upper"] + 1
        elif ascii >= 97 and ascii <= 122:
            my_dict["lower"] = my_dict["lower"] + 1
    return my_dict


inpStr = input("Enter string =")

res = countCh(inpStr)
print(res["upper"])
print(res["lower"])
