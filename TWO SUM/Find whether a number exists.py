def find_number(nums, target):
    for num in nums:
        if target == num:
            return "Found"
    return "Not Found"

nums = [3, 8, 12, 5, 9]
target = 12

print(find_number(nums,target))