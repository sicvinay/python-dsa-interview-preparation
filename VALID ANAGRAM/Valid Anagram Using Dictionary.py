def valid_anagram_dictionary(str1,str2):
    dict1 = {}
    dict2 = {}
    if len(str1)!=len(str2):
        return False

    for char in str1:
        if char not in dict1:
            dict1[char] = 1
        else:
            dict1[char] +=1

    for char in str2:
        if char not in dict2:
            dict2[char] = 1
        else:
            dict2[char] +=1
    return dict1 == dict2

str1 = "anagram"
str2 = "nagaram"

print(valid_anagram_dictionary(str1, str2))
