
def find_all_odd_or_even_nums(nums):
    odd = []
    even = []
    for num in nums:
        if num%2 == 0:
            even.append(num)
        else:
            odd.append(num)

    return odd, even

nums = [3, 8, 12, 5, 9, 14, 17, 20]

print(find_all_odd_or_even_nums(nums))