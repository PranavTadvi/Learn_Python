# f = open("hello.txt", "r")

# # print(f.read(5))
# # print(f.read(5))
# # print(f.readline())
# print(f.readlines())
# f.close()


with open("hello.txt", "r") as f:
    print(f.read())
