"""
   *
  * *
 *   *
*******
"""

# for row in range(1, 5):
#     for col in range(1, 8):
#         if row == 4 or row + col == 5 or col - row == 3:
#             print("*", end=" ")
#         else:
#             print(" ",end=" ")
#     print()


n = int(input("Enter value="))


for row in range(1, n + 1):

    for col in range(1, n * 2):

        if row == n or row + col == n + 1 or col - row == n - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
