"""
Question 3: Find the second-largest number in an array.

Given an array of integers, find and return
the second-largest distinct number.

Do not use max(), sorted(), sort() or set().

Example 1:
Input: [7, 1, 5, 3, 6, 4]
Output: 6

Example 2:
Input: [10, 10, 8, 5, 3]
Output: 8

Example 3:
Input: [-10, -3, -8, -2]
Output: -3

Example 4:
Input: [5, 5, 5]
Output: None

Example 5:
Input: [5]
Output: None

Example 6:
Input: [2, 8, 10, 15]
Output: 10

Assumption:
The input array contains at least one element.

Expected time complexity: O(n)
Expected space complexity: O(1)
"""

def find_second_largest(nums):
    first_largest = float("-inf")
    second_largest = float("-inf")
    for num in nums:
        if num > first_largest:
            second_largest = first_largest
            first_largest = num

        elif num > second_largest  and num != first_largest:
            second_largest = num
    if second_largest == float("-inf"):
        return None

    return second_largest


nums = [5,5,5]
print(find_second_largest(nums))