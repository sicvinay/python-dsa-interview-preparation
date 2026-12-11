#with slicing
# def palindrome(text):
#     return text == text[::-1]
#
#
# text = "vinay"
# # print(palindrome(text))
# if palindrome(text):
#     print("It is palindrome")
# else:
#     print("Not palindrome")

#without using slicing

def is_palindrome(text):
    str = ""
    for char in text:
        str = char + str

    return str == text

text = "madam"
print(is_palindrome(text))
