"""
Question 2: Find the largest number in an array.

Given an array of integers, find and return
the largest number.

Do not use max() or sorted().

Example 1:
Input: [7, 1, 5, 3, 6, 4]
Output: 7

Example 2:
Input: [1, 2, 3, 4, 5]
Output: 5

Example 3:
Input: [-10, -3, -8, -2]
Output: -2

Example 4:
Input: [5]
Output: 5

Assumption:
The input array contains at least one element.
"""

def find_largest(nums):
    largest_num = nums[0]
    for num in nums:
        if num > largest_num:
            largest_num = num

    return largest_num


nums = [7, 1, 5, 3, 6, 4]
print(find_largest(nums))