
def find_index(nums, target):
    for i, num in enumerate(nums):
        if target == num:
            return i
    return "Not Found"

nums = [4, 7, 10, 15, 20]
target = 15

print (find_index(nums,target))