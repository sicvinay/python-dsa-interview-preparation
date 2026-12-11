# Two Sum — LeetCode 1

## Problem
Given an integer array and a target, return the indices of two distinct elements whose sum equals the target. The standard problem guarantees exactly one solution; indices may be returned in either order. The local implementation additionally returns an empty list when no pair exists.

Example: nums = [2, 7, 11, 15], target = 9 → [0, 1].

Constraints: 2 ≤ n ≤ 10,000; values and target are between -10^9 and 10^9 in the standard problem.

## Prerequisites
Practice [pair enumeration](print_every_possible_unique_pair.py), [complement subtraction](calculate_the_required_number_using_subtraction.py), and [set lookup](find_whether_a_required_number_exists_using_a_set.py).

## Approaches

### Brute force (reference, not an existing solution file)
```python
def two_sum_brute(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []
```

### Optimized — hash map
The existing [two_sum.py](two_sum.py) stores previously seen values and indices. For each value, calculate target minus value, check the dictionary, then insert the current value. Checking before inserting prevents reusing the same index.

Trace: at index 0, store 2 → 0; at index 1, complement of 7 is 2, so return [0, 1].

| Approach | Time | Auxiliary space |
|---|---|---|
| Nested loops | O(n²) | O(1) |
| Hash map | O(n) expected | O(n) |

## Test cases (expected, not executed)

| nums | target | Expected | Purpose |
|---|---:|---|---|
| [2,7,11,15] | 9 | [0,1] | Typical |
| [3,2,4] | 6 | [1,2] | Non-first pair |
| [3,3] | 6 | [0,1] | Equal values, distinct indices |
| [-3,4,3,90] | 0 | [0,2] | Negative and zero target |
| [0,4,0] | 0 | [0,2] | Zero values |
| [1,2,3] | 9 | [] | Local extension: no solution |
| [] | 0 | [] | Local extension: empty input |

For valid pairs, assert distinct indices, valid bounds and correct sum; accept either index order.

## Revision
Explain why lookup precedes insertion and why a set alone cannot directly return indices. Independently implement both approaches before marking mastery.
