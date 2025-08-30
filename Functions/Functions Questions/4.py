def isPrime(num):

    count = 0

    for i in range(1, num + 1):

        if num % i == 0:
            count = count + 1

    if count == 2:
        return "Prime"
    else:
        return "Not prime"


inpNum = int(input("Enter a num ="))

res = isPrime(inpNum)

print(res)
