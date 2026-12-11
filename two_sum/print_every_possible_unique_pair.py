def print_unique_pairs(nums):
    for i in range(len(nums)-1):
        for j in range(i+1,len(nums)):
            if nums[i] != nums[j]:
                print(f"({nums[i]},{nums[j]})")



nums = [10, 20, 30, 40]
print_unique_pairs(nums)
