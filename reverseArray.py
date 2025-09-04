nums = [9,1,2,3,8,7,5,3,4]
low = 0
high = len(nums) - 1
mid = (low + high) // 2
while low <= mid:
    if nums[low] < nums[high]:
        tmp = nums[high]
        nums[high] = nums[low]
        nums[low] = tmp
        high -= 1
    low += 1
        
print(nums)
