# nums = input().split()
# print(nums)
# nums[0]=int(nums[0])
# print(nums)
# print(1>2)


# nums = input().split()
# print(nums)
# for i in range(len(nums)):
#     nums[i]=int(nums[i])
# print(nums)

# nums = input().split()
# print(nums)
# for i in range(len(nums)):
#     nums[i]=int(nums[i])**2
# print(nums)


# nums = input().split()
# print(nums)
# for i in range(len(nums)):
#     if i%2==0:
#         nums[i]=int(nums[i])**2
#     else:
#         nums[i]=int(nums[i])**3
# print(nums)


# index 1,4 is square
# nums = list(map(int,input().split()))
# for i in range (1,len(nums)):
#     if i*i>len(nums):
#         break
#     nums[i*i]=nums[i*i]**2
# print(nums)

# min 
nums = list(map(int,input().split()))
curr_min = float('inf')
for i in range(len(nums)):
    if curr_min>nums[i]:
        curr_min=nums[i]
print(curr_min)

# nums = list(map(int,input().split()))
# curr_max = float('fin')
# for i in range(len(nums)):
#     if curr_max<nums[i]:
#         curr_max=nums[i]
# print(curr_max)