# Valid Anagram — LeetCode 242

## Problem
Return True if two strings contain exactly the same characters with the same frequencies, regardless of order; otherwise return False.

Example: "anagram", "nagaram" → True; "rat", "car" → False.

Standard constraints: 1 ≤ each string length ≤ 50,000; lowercase English letters. Empty strings are included below as local extensions.

## Prerequisites
Practice [character counting](count_characters_in_a_string.py), [duplicate characters](find_duplicate_characters.py), and [dictionary comparison](compare_two_dictionaries.py).

## Approaches

### Baseline — repeated search and removal (reference)
```python
def anagram_brute(s, t):
    if len(s) != len(t):
        return False
    remaining = list(t)
    for ch in s:
        if ch not in remaining:
            return False
        remaining.remove(ch)
    return True
```

### Sorting
The existing [sorting solution](solve_valid_anagram_using_sorting.py) checks length and compares sorted character lists.

### Optimized — frequency dictionaries
The existing [dictionary solution](valid_anagram_using_dictionary.py) checks length, counts characters separately and compares both dictionaries.

### Fixed-size counting array (reference, lowercase a–z only)
```python
def anagram_counting(s, t):
    if len(s) != len(t):
        return False
    counts = [0] * 26
    for a, b in zip(s, t):
        counts[ord(a) - ord('a')] += 1
        counts[ord(b) - ord('a')] -= 1
    return all(c == 0 for c in counts)
```

| Approach | Time | Auxiliary space |
|---|---|---|
| Repeated search/removal | O(n²) | O(n) |
| Sorting | O(n log n) | O(n) |
| Dictionaries | O(n) expected | O(k), distinct characters |
| Counting array | O(n) | O(1), fixed alphabet |

Bounds assume equal-length inputs of length n; unequal lengths return immediately. Dictionary space is also O(1) under the fixed 26-letter alphabet.

## Test cases (expected, not executed)

| s | t | Expected | Purpose |
|---|---|---|---|
| anagram | nagaram | True | Typical |
| rat | car | False | Different characters |
| aab | aba | True | Repeated characters |
| aab | abb | False | Frequency mismatch |
| ab | abc | False | Different lengths |
| a | a | True | Single character |
| "" | "" | True | Local extension |
| "" | a | False | Local extension |

For Unicode or mixed-case inputs, use the dictionary or sorting approach; the counting array is restricted to lowercase English letters.

## Revision
Explain why comparing sets is insufficient, why the length check matters, and how frequency counting handles repeated characters.
