def find_duplicates_list(nums):
    seen = []
    duplicates = []
    for num in nums:
        if num in seen:
            duplicates.append(num)
        else:
            seen.append(num)
    return duplicates

nums = [1, 2, 3, 1, 4, 2, 5, 3, 6]
print(find_duplicates_list(nums))
