def find_pair_of_sum_to_target(nums,target):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i] + nums[j] == target:
                print(f"({nums[i]},{nums[j]})")



nums = [2, 7, 11, 15, 3, 6]
target = 9
find_pair_of_sum_to_target(nums,target)
