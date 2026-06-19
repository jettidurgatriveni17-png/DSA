# nums = input().split()
# s = 0
# for i in nums:
#     print(int(i)*int(i))
#     s+=int(i)*int(i)
# print(s)

# sum of square of all numbers
# printing square of all number
# nums = input().split()
# s = 1
# for i in nums:
#     x = int(i)*int(i) 
#     print("square",x)
# print("sum",s)

# print all unique pair combination 
# nums = input().split(",")
# for i in range(1,6):
#     print(nums[0],nums[i])

nums = input().split(",")
l=len(nums)
for j in range(l):
    for i in range(j+1,l):
        print(nums[j],nums[i])