# Contains Duplicate — LeetCode 217

## Problem
Given an integer array, return True if any value appears at least twice; otherwise return False.

Example: [1, 2, 3, 1] → True; [1, 2, 3, 4] → False.

Standard constraints: 1 ≤ n ≤ 100,000; values between -10^9 and 10^9. Empty input is included as a local extension.

## Prerequisites
- [Find unique elements](find_unique_elements_using_a_set.py)
- [Count unique elements](count_unique_elements.py)
- [Set membership](check_whether_an_element_exists_in_a_set.py)
- [First repeated element](find_the_first_repeated_element_using_a_set.py)

The first-repeated-element exercise returns a value or None, whereas this problem returns a Boolean.

## Approaches (reference solutions for revision)
No dedicated Boolean solution file was present at the documentation baseline.

### Brute force
```python
def contains_duplicate_brute(nums):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                return True
    return False
```

### Sorting
```python
def contains_duplicate_sorting(nums):
    ordered = sorted(nums)
    for i in range(1, len(ordered)):
        if ordered[i] == ordered[i - 1]:
            return True
    return False
```

### Optimized — hash set
```python
def contains_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False
```

Alternative: compare len(set(nums)) with len(nums); this builds the entire set instead of returning early.

| Approach | Time | Auxiliary space |
|---|---|---|
| Nested loops | O(n²) | O(1) |
| Sorting copy | O(n log n) | O(n) |
| Hash set | O(n) expected | O(n) |

## Test cases (expected, not executed)

| nums | Expected | Purpose |
|---|---|---|
| [1,2,3,1] | True | Non-adjacent duplicate |
| [1,2,3,4] | False | All distinct |
| [1,1,1] | True | Repeated more than twice |
| [-1,0,-1] | True | Negative values |
| [0,0] | True | Zero values |
| [7] | False | Single element |
| [] | False | Local extension |

## Revision
Implement the Boolean solution independently, explain why a set is preferable to a list for membership, and verify the test cases before marking the problem complete.
