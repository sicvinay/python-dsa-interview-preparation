def count_occurances(target, nums):
    seen = {}
    for num in nums:
        if num not in seen:
            seen[num] = 1
        else:
            seen[num] = seen[num] + 1

    return seen.get(target, 0)

target = 5
nums = [2,6,8,4,2,2]
print(count_occurances(target, nums))