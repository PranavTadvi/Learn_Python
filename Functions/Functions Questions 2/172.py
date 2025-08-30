# def isPalinrome(my_str):
#     new_str = ""
#     for ch in range(len(my_str) - 1, -1, -1):
#         new_str = new_str + my_str[ch]

#     if new_str == my_str:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")


# isPalinrome("novnon")


def isPalinrome(my_str):

    if my_str == my_str[::-1]:
        print("Palindrome")
    else:
        print("Not Palindrome")


isPalinrome("nonnon")
