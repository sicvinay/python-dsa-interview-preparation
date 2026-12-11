def find_first_repeated_element_set(nums):
        seen = set()
        for num in nums:
            if num in seen:
                return num
            else:
                seen.add(num)
        return None

nums = [10, 20, 30, 20, 40, 10]
print(find_first_repeated_element_set(nums))
