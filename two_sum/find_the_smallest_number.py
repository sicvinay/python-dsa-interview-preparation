

def findsmallest(nums):
    smallest = nums[0]
    for i in nums:
        if i < smallest:
            smallest = i

    return smallest

nums = [4, 7, 10, 15, 20]

print(findsmallest(nums))