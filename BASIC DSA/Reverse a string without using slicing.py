# def reverse_string(str):
#     reversed_text = ""
#     for char in str:
#         reversed_text = char + reversed_text
#     return reversed_text
#
# str = "vinay"
# print(reverse_string(str))


#using while loop
def reverse_string(str):
    reversed_text = ""
    index = 0
    while index < len(str):
        reversed_text = str[index] + reversed_text
        index +=1

    return reversed_text
str = "vinay"
print(reverse_string(str))

#using start and stop


