def find_largest(nums):
    largest = nums[0]

    for i in range(len(nums)):
        if nums[i] > largest:
            largest = nums[i]

    return largest

nums = [12, 5, 27, 8, 19]

print(find_largest(nums))
