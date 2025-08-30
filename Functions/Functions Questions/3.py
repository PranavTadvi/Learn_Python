myList = [50, 60, 60, 70, 80, 70, 90]


def uniqueList(inpList):
    newSet = set(inpList)
    result = list(newSet)
    return result


finalRes = uniqueList(myList)

print(finalRes)