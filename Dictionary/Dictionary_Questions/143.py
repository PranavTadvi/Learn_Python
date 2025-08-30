list1 = ["Ten", "Twenty", "Thirty"]
list2 = [10, 20, 30]

nums = {}

for i in range(0, len(list1)):
    nums[list1[i]] = list2[i]

print(nums)
