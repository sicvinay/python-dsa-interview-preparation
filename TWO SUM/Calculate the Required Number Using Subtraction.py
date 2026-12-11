def calculate_using_subtraction(nums,target):
    result = []
    for num in nums:
        sum = target - num
        result.append(sum)

    return result

nums = [2, 7, 11, 15]
target = 9
print(calculate_using_subtraction(nums, target))

