nums = input().split()
l = len(nums)
list2=[]
# nums.reverse()
# nums = nums[::-1]
for i in range(1,l+1):
    list2.append(nums[l-i])
nums = list2
for i in range(l):
    for j in range(i+1,l):
        print(nums[i],nums[j])
