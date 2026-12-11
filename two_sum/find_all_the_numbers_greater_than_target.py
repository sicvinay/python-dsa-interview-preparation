
def find_nums_greater_than_target(nums,target):
    ls = []
    for num in nums:
        if num > target:
            ls.append(num)
    return ls

nums = [3, 15, 7, 22, 10, 30]
target = 10

print(find_nums_greater_than_target(nums, target))