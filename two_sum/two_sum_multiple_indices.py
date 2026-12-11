def two_sum_all(nums, target):
    seen = {}
    result = []

    for i, num in enumerate(nums):
        needed = target - num

        if needed in seen:
            for previous_index in seen[needed]:
                result.append([previous_index, i])

        if num not in seen:
            seen[num] = []

        seen[num].append(i)

    return result


nums = [2, 7, 11, 15, -2, 4, 5]
target = 9

print(two_sum_all(nums, target))
