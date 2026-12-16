"""
Question 5: Find all possible pairs in an array.

Given an array of integers, return all possible
pairs of elements where the second element's
index is greater than the first element's index.

Do not pair an element with itself by index.
Do not repeat pairs in reverse order.

Example 1:
Input: [1, 2, 3]
Output: [(1, 2), (1, 3), (2, 3)]

Example 2:
Input: [7, 1, 5, 3]
Output: [(7, 1), (7, 5), (7, 3),
         (1, 5), (1, 3), (5, 3)]

Example 3:
Input: [5]
Output: []

Example 4:
Input: [2, 2, 3]
Output: [(2, 2), (2, 3), (2, 3)]

Expected time complexity: O(n²)
Expected auxiliary space complexity: O(1)
Output space complexity: O(n²)
"""

def find_all_pairs(nums):
    result = []
    for i in range(len(nums)-1):
        for j in range(i+1,len(nums)):
                result.append((nums[i],nums[j]))
    return result


nums = [2, 2, 3]
print(find_all_pairs(nums))