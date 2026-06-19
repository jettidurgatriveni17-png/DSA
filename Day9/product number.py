# def factorial(n):
#     if n == 0:
#         return 1
#     return n*factorial(n-1)
# print(factorial(6))

# nums = [1,2,3,4,5]
# def split(nums):
#     l=len(nums)
#     return [nums[0:l//2],nums[l//2:]]
# print(split(nums))

nums = [1,2,3,4,5]
def split(nums):
    if len(nums)<=1: return nums
    l=len(nums)
    left = nums[0:l//2]
    right = nums[l//2:]
    print(split(left),split(right))
    return nums
print(split(nums))