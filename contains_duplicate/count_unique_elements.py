def find_duplicates_set(nums):
    unique = set()
    for num in nums:
        unique.add(num)
    return unique

nums = [1, 2, 3, 1, 4, 2, 5, 3, 6]
print(len(find_duplicates_set(nums)))