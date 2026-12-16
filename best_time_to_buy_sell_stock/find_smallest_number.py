"""
Question 1: Find the smallest number in an array.

Given an array of integers, find and return
the smallest number.

Do not use min() or sorted().

Example 1:
Input: [7, 1, 5, 3, 6, 4]
Output: 1

Example 2:
Input: [10, 8, 6, 4, 2]
Output: 2

Example 3:
Input: [-3, -8, 0, 5, 2]
Output: -8

Example 4:
Input: [5]
Output: 5

Assumption:
The input array contains at least one element.
"""

def find_smallest(nums):
    smallest_num = nums[0]
    for num in nums:
        if num < smallest_num:
            smallest_num = num

    return smallest_num

nums = [7, 1, 5, 3, 6, 4]
print(find_smallest(nums))