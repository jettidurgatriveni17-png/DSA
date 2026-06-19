def bubblesort(nums):
    l=len(nums)
    c = 0
    for j in range(l):
        swapped = False
        for i in range(l -1-j):
            c += 1
            if nums[i] > nums[i+1]:
                nums[i], nums[i+1] = nums[i+1],nums[i]
                swapped = True
            print(c,j,i)
        if  not swapped:
            break
    return nums
    
nums = list(range(50))
print(bubblesort(nums))