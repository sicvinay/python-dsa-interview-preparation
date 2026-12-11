def count_the_number_of_unique_pairs(nums):
    count = 0
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            count += 1

    return count


nums = [10, 20, 30, 40]
print(count_the_number_of_unique_pairs(nums))
