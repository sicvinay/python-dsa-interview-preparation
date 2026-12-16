"""
Question 4: Find the difference between the largest
and smallest numbers in an array.

Given an array of integers, find the largest and
smallest numbers and return their difference.

Do not use min(), max(), sorted() or sort().

Try to solve this using a single loop.

Example 1:
Input: [7, 1, 5, 3, 6, 4]
Output: 6

Example 2:
Input: [10, 20, 30, 40]
Output: 30

Example 3:
Input: [-10, -3, -8, -2]
Output: 8

Example 4:
Input: [5, 5, 5]
Output: 0

Example 5:
Input: [5]
Output: 0

Assumption:
The input array contains at least one element.

Expected time complexity: O(n)
Expected space complexity: O(1)
"""

def find_max_min_difference(nums):
    max = float("-inf")
    min = float("inf")          #new learning
    for num in nums:
        if num > max:
            max = num
        if num < min:
            min = num

    return max - min


nums = [7, 1, 5, 3, 6, 4]
print(find_max_min_difference(nums))