def compare_two_dict(dict1,dict2):
    if dict1 == dict2:
        return True
    else:
        return False


dict1 = {'a': 2, 'b': 1}
dict2 = {'b': 1, 'a': 2}


print(compare_two_dict(dict1,dict2))
