def find_number_using_set(nums, target):
    seen = set()
    for num in nums:
        required = target - num

        if required in seen:
            return True

        seen.add(num)
    return False

nums = [2, 7, 11, 15]
target = 9
print(find_number_using_set(nums, target))