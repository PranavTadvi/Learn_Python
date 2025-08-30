# ODD EVEN CHECK USE 2 FUNCTIONS


def add(num1, num2):

    sum = num1 + num2

    return sum


def isOdd_OR_EVEN(num):

    if num % 2 == 0:
        print("Even")
        return "Even"
    else:
        print("Odd")
        return "Odd"


x = int(input("Enter num1 ="))
y = int(input("Enter num2 ="))

res = add(x, y)

isOdd_OR_EVEN(res)

print(isOdd_OR_EVEN(res))