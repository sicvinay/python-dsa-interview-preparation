"""
Question 1: Immutable Objects and Variable Reassignment

Topic:
    Variables, object references and immutability.

Objective:
    Understand how Python variables reference integer objects
    and how reassignment affects those references.

Questions:
    1. Predict the output of both print statements.
    2. Explain why reassigning 'a' does not affect 'b'.
    3. Explain how Python handles object references internally.

Expected Output:
    20
    10

Explanation:
    1. a = 10
       Variable 'a' references an integer object with value 10.

    2. b = a
       Both 'a' and 'b' reference the same integer object (10).

    3. a = 20
       Variable 'a' is reassigned to an integer object with
       value 20. Variable 'b' continues to reference 10.

    4. Integers are immutable in Python, meaning their values
       cannot be modified in place.

Object Reference Visualization:

    Before reassignment:
        a ----> [10] <---- b

    After reassignment:
        a ----> [20]
        b ----> [10]

Key Takeaways:
    - Python variables are names that reference objects.
    - Multiple variables can reference the same object.
    - Reassignment changes the reference, not the original object.
    - Integers are immutable.
    - Reassignment and mutation are different operations.
    - Reassignment works the same way for mutable objects too.

Common Mistake:
    Assuming that both variables will print 20 because they
    initially reference the same object.

Interview Answer:
    Initially, both variables reference the same integer object
    with value 10. When 'a' is reassigned to 20, its reference
    changes, while 'b' continues to reference the original
    integer object. Therefore, the output is 20 and 10.
"""

a = 10
b = a
a = 20

print(a)
print(b)


"""
Question 2: Mutable Objects and Shared References

Topic:
    Variables, object references and mutability.

Objective:
    Understand how modifying a mutable object affects multiple
    variables referencing the same object.

Expected Output:
    [10, 20, 30, 40]
    [10, 20, 30, 40]

Explanation:
    1. a = [10, 20, 30]
       Variable 'a' references a list object.

    2. b = a
       Variable 'b' references the same list object.
       No independent copy of the list is created.

    3. a.append(40)
       The append() method modifies the existing list object
       in place without changing its identity.

    4. Since both variables reference the same list object,
       the modification is visible through both 'a' and 'b'.

Object Reference Visualization:

    Before mutation:
        a ----> [10, 20, 30] <---- b

    After mutation:
        a ----> [10, 20, 30, 40] <---- b

Key Takeaways:
    - Lists are mutable objects in Python.
    - Assignment does not create an independent copy.
    - append() modifies the existing list in place.
    - Mutation is visible through all references to that object.
    - The 'is' operator checks whether two variables reference
      the same object.

Common Mistake:
    Assuming that b = a creates an independent copy of the list.

Interview Answer:
    Both variables reference the same list object. Since lists
    are mutable, calling append() modifies the existing object
    in place. Therefore, both variables display the updated list.
"""

a = [10, 20, 30]
b = a

a.append(40)

print(a)
print(b)

print(id(a))
print(id(b))
print(a is b)

"""
Question 3: Mutable Objects and Reassignment

Topic:
    Mutable objects, object references and reassignment.

Objective:
    Understand the difference between modifying an existing
    list and reassigning a variable to another list.

Expected Output:
    [40, 50, 60]
    [10, 20, 30]
    False

Explanation:
    1. a = [10, 20, 30]
       Variable 'a' references a list object.

    2. b = a
       Both variables reference the same list object.
       No independent copy is created.

    3. a = [40, 50, 60]
       A new list object is created, and variable 'a'
       is reassigned to reference the new list.

    4. Variable 'b' continues to reference the original list.

    5. a is b returns False because both variables now
       reference different objects.

Object Reference Visualization:

    Before reassignment:
        a ----> [10, 20, 30] <---- b

    After reassignment:
        a ----> [40, 50, 60]
        b ----> [10, 20, 30]

Key Takeaways:
    - Lists are mutable objects.
    - Reassignment does not modify the original object.
    - Reassignment works the same way for mutable and
      immutable objects.
    - The 'is' operator compares object identity.
    - Mutation and reassignment are different operations.

Common Mistake:
    Assuming that because lists are mutable, reassigning
    one variable will also affect the other variable.

Interview Answer:
    Initially, both variables reference the same list object.
    When 'a' is reassigned to a new list, its reference changes,
    while 'b' continues to reference the original list.
    Therefore, both variables reference different objects,
    and the identity comparison returns False.
"""

a = [10, 20, 30]
b = a

a = [40, 50, 60]

print(a)
print(b)
print(a is b)


"""
Question 4: Equality vs Identity

Topic:
    Equality operator (==) and identity operator (is).

Objective:
    Understand the difference between comparing object values
    and comparing object identities.

Expected Output:
    True
    False
    True
    True

Explanation:
    1. a = [10, 20, 30]
       Creates a list object referenced by variable 'a'.

    2. b = [10, 20, 30]
       Creates a separate list object with identical values.

    3. c = a
       Variable 'c' references the same list object as 'a'.
       No new list object is created.

    4. a == b returns True because both lists contain
       identical values.

    5. a is b returns False because they reference
       different list objects.

    6. a == c returns True because their values are equal.

    7. a is c returns True because both variables
       reference the same list object.

Object Reference Visualization:

    a ----> [10, 20, 30] <---- c

    b ----> [10, 20, 30]

Total Distinct List Objects:
    2

Key Takeaways:
    - == compares object equality.
    - is compares object identity.
    - Two different objects can have identical values.
    - Assignment does not create an independent copy.
    - id() returns the identity of an object.
    - Use 'is None' instead of '== None' when checking for None.

Common Mistake:
    Assuming that objects containing identical values
    must also have identical object identities.

Interview Answer:
    The equality operator (==) checks whether two objects
    are equal in value, whereas the identity operator (is)
    checks whether both variables reference the same object.
    Two separate objects can be equal without being identical.
"""

a = [10, 20, 30]
b = [10, 20, 30]
c = a

print(a == b)
print(a is b)
print(a == c)
print(a is c)


"""
Question 5: Independent List Copy

Topic:
    List copying, mutability and object references.

Objective:
    Understand how the copy() method creates a separate
    list object and how modifications affect both lists.

Expected Output:
    [10, 20, 30, 40]
    [10, 20, 30]
    False
    False

Explanation:
    1. a = [10, 20, 30]
       Creates a list object referenced by variable 'a'.

    2. b = a.copy()
       Creates a new list object containing references
       to the same elements as the original list.

    3. a.append(40)
       Modifies the original list without affecting
       the copied list.

    4. a == b returns False because the lists contain
       different values.

    5. a is b returns False because both variables
       reference different list objects.

Object Reference Visualization:

    Before modification:
        a ----> [10, 20, 30]
        b ----> [10, 20, 30]

    After modification:
        a ----> [10, 20, 30, 40]
        b ----> [10, 20, 30]

Total Distinct List Objects:
    2

Key Takeaways:
    - b = a shares the existing list object.
    - b = a.copy() creates a new outer list object.
    - copy() performs a shallow copy.
    - Appending to the original list does not affect
      the copied list.
    - Nested mutable objects may still be shared.

Common Mistake:
    Assuming that copy() creates independent copies
    of every nested object inside a list.

Interview Answer:
    The copy() method creates a shallow copy of the original
    list. Both variables reference separate outer list objects.
    Therefore, appending an element to the original list does
    not affect the copied list.

Time Complexity:
    O(n) for copying the list.

Space Complexity:
    O(n) for storing the copied list.
"""

a = [10, 20, 30]
b = a.copy()

a.append(40)

print(a)
print(b)
print(a == b)
print(a is b)


"""
Question 6: Shallow Copy with Nested Lists

Topic:
    Shallow copy, nested lists and object references.

Objective:
    Understand how shallow copying behaves when a list
    contains other mutable objects.

Expected Output:
    [[10, 20, 50], [30, 40]]
    [[10, 20, 50], [30, 40]]
    True
    False
    True

Explanation:
    1. a = [[10, 20], [30, 40]]
       Creates an outer list containing two nested lists.

    2. b = a.copy()
       Creates a new outer list but retains references
       to the original nested lists.

    3. a[0].append(50)
       Modifies the first nested list in place.

    4. Since both outer lists reference the same nested
       lists, the modification is visible through both
       'a' and 'b'.

    5. a == b returns True because their values are equal.

    6. a is b returns False because they reference
       different outer list objects.

    7. a[0] is b[0] returns True because they reference
       the same nested list object.

Object Reference Visualization:

    a ----> Outer List A
              |       |
              v       v
         [10,20,50] [30,40]
              ^       ^
              |       |
    b ----> Outer List B

Total Distinct List Objects:
    4 (two outer lists and two nested lists).

Key Takeaways:
    - Shallow copy creates a new outer object.
    - Nested objects are not recursively copied.
    - Nested mutable objects remain shared.
    - Modifying a shared nested object affects both lists.
    - Shallow copy does not provide complete independence
      when nested mutable objects are present.

Common Mistake:
    Assuming that a shallow copy creates independent
    copies of all nested objects.

Interview Answer:
    A shallow copy creates a new outer object but retains
    references to the original nested objects. Therefore,
    modifying a nested mutable object affects both the
    original and copied lists.

Time Complexity:
    O(n), where n is the number of elements in the outer list.

Space Complexity:
    O(n) for storing the new outer list and its references.
"""

a = [[10, 20], [30, 40]]
b = a.copy()

a[0].append(50)

print(a)
print(b)
print(a == b)
print(a is b)
print(a[0] is b[0])


"""
Question 7: Deep Copy with Nested Lists

Topic:
    Deep copy, nested lists and object references.

Objective:
    Understand how deep copying behaves when a list
    contains nested mutable objects.

Expected Output:
    [[10, 20, 50], [30, 40]]
    [[10, 20], [30, 40]]
    False
    False
    False
    False

Explanation:
    1. a = [[10, 20], [30, 40]]
       Creates an outer list containing two nested lists.

    2. b = copy.deepcopy(a)
       Creates a new outer list and recursively copies
       both nested lists.

    3. a[0].append(50)
       Modifies the first nested list of 'a' without
       affecting the corresponding nested list of 'b'.

    4. a == b returns False because their values differ.

    5. a is b returns False because they reference
       different outer list objects.

    6. a[0] is b[0] returns False because they reference
       different nested list objects.

    7. a[1] is b[1] returns False even though their values
       are identical, because deepcopy() created separate
       nested list objects.

Object Reference Visualization:

    a ----> Outer List A
              |       |
              v       v
         [10,20,50] [30,40]

    b ----> Outer List B
              |       |
              v       v
          [10,20]   [30,40]

Total Distinct List Objects:
    6 (two outer lists and four nested lists).

Key Takeaways:
    - Deep copy recursively copies nested mutable objects.
    - Modifying a nested list does not affect its deep copy.
    - Identical values do not imply identical object identities.
    - Nested lists are copied even if they are never modified.
    - Immutable objects, such as integers, may still be reused.

Common Mistake:
    Assuming that deepcopy() only creates independent copies
    of nested objects that are subsequently modified.

Interview Answer:
    A shallow copy creates a new outer object but retains
    references to nested objects. A deep copy recursively
    copies nested mutable objects, providing independence
    between the original and copied nested lists.

Time Complexity:
    O(n) for ordinary nested lists, where n represents
    the total number of elements and references traversed.

Space Complexity:
    O(n) for storing the copied structure and tracking
    copied objects.
"""

import copy

a = [[10, 20], [30, 40]]
b = copy.deepcopy(a)

a[0].append(50)

print(a)
print(b)
print(a == b)
print(a is b)
print(a[0] is b[0])
print(a[1] is b[1])



"""
Question 8: Shallow Copy, Mutation and Reassignment

Difficulty:
    Intermediate

Topic:
    Shallow copy, mutation, index assignment and object identity.

Objective:
    Understand the difference between modifying a shared
    nested list and replacing a nested list reference
    inside an independent outer list.

Questions:
    1. Predict the output of print(a).
    2. Predict the output of print(b).
    3. Predict the output of print(a == b).
    4. Predict the output of print(a is b).
    5. Predict the output of print(a[0] is b[0]).
    6. Predict the output of print(a[1] is b[1]).
    7. Determine the total number of distinct list objects.
    8. Explain the difference between append() and
       replacing an element using index assignment.

Expected Output:
    [[10, 20, 50], [60, 70]]
    [[10, 20, 50], [30, 40]]
    False
    False
    True
    False

Step-by-Step Explanation:

    Step 1:
        a = [[10, 20], [30, 40]]

        Creates one outer list and two nested lists.

    Step 2:
        b = a.copy()

        Creates a new outer list but retains references
        to the original nested lists.

        Object References:

        a[0] ----> [10, 20] <---- b[0]
        a[1] ----> [30, 40] <---- b[1]

        Total distinct list objects: 4

    Step 3:
        a[0].append(50)

        Modifies the first nested list in place.
        Since both a[0] and b[0] reference the same
        nested list, the change is reflected in both.

        Object References:

        a[0] ----> [10, 20, 50] <---- b[0]
        a[1] ----> [30, 40]     <---- b[1]

        a = [[10, 20, 50], [30, 40]]
        b = [[10, 20, 50], [30, 40]]

        Total distinct list objects: 4

    Step 4:
        a[1] = [60, 70]

        Creates a new nested list and replaces the
        reference stored at index 1 in the outer list a.

        Since a and b are independent outer lists,
        replacing a[1] does not affect b[1].

        Object References:

        a[0] ----> [10, 20, 50] <---- b[0]
        a[1] ----> [60, 70]
        b[1] ----> [30, 40]

        a = [[10, 20, 50], [60, 70]]
        b = [[10, 20, 50], [30, 40]]

        Total distinct list objects: 5

Output Explanation:

    print(a)
        [[10, 20, 50], [60, 70]]

    print(b)
        [[10, 20, 50], [30, 40]]

    print(a == b)
        False, because the contents are different.

    print(a is b)
        False, because a and b reference different
        outer list objects.

    print(a[0] is b[0])
        True, because both reference the same first
        nested list object.

    print(a[1] is b[1])
        False, because they reference different
        second nested list objects.

Total Distinct List Objects:
    5

    Object 1: Outer list a
    Object 2: Outer list b
    Object 3: [10, 20, 50]
    Object 4: [30, 40]
    Object 5: [60, 70]

Difference Between append() and Index Assignment:

    a[0].append(50):
        Modifies the contents of an existing nested list.
        The identity of the nested list remains unchanged.
        The modification is visible through both a and b.

    a[1] = [60, 70]:
        Modifies the outer list by replacing a reference
        with a reference to a newly created nested list.
        The modification is visible only through a.

    Both operations are mutations, but they modify
    different list objects.

Key Takeaways:
    - Shallow copy creates an independent outer list.
    - Nested objects initially remain shared.
    - append() modifies an existing list in place.
    - Index assignment replaces an element reference.
    - Modifying a shared nested object affects both lists.
    - Replacing a reference in an independent outer list
      does not affect the other outer list.
    - == compares object values.
    - is compares object identities.

Common Mistakes:
    - Assuming shallow copy creates independent nested lists.
    - Assuming append() creates a new list.
    - Assuming index assignment modifies the existing
      nested object.
    - Assuming both outer lists are affected by replacing
      a nested list reference.
    - Confusing equality with identity.

Time Complexity:
    list.copy()      : O(n)
    list.append()    : Amortized O(1)
    Index assignment : O(1)
    Identity (is)    : O(1)
    Equality (==)    : Depends on the number and structure
                       of elements being compared.

Space Complexity:
    Shallow copy     : O(n) additional space for references
                       in the new outer list.

Interview Question:
    What happens when you modify a nested list versus
    replacing a nested list after performing a shallow copy?

Interview Answer:
    A shallow copy creates a new outer list but shares
    references to the original nested objects.

    When we modify a shared nested object using append(),
    the modification is reflected in both lists.

    However, when we replace a nested list using index
    assignment, only the reference in that particular
    outer list changes.

    Therefore, the other outer list continues to reference
    the original nested object.
"""

a = [[10, 20], [30, 40]]
b = a.copy()

a[0].append(50)
a[1] = [60, 70]

print(a)
print(b)
print(a == b)
print(a is b)
print(a[0] is b[0])
print(a[1] is b[1])



"""
Question 9: Nested List Mutation vs Replacement

Difficulty:
    Intermediate

Topic:
    Shallow copy, nested list mutation and index assignment.

Objective:
    Understand the difference between modifying the contents
    of a shared nested list and replacing its reference.

Questions:
    1. Predict all six print statement outputs.
    2. Identify which nested objects are shared.
    3. Explain which operations modify shared objects.
    4. Determine the total number of distinct list objects.
    5. Explain the difference between:
           b[0][0] = 100
           b[1] = [200, 300]

Expected Output:
    [[100, 2], [3, 4]]
    [[100, 2], [200, 300]]
    False
    False
    True
    False

Step-by-Step Explanation:

    Step 1:
        a = [[1, 2], [3, 4]]

        Creates one outer list and two nested lists.

    Step 2:
        b = a.copy()

        Creates a new outer list while retaining references
        to the original nested lists.

        a[0] ----> [1, 2] <---- b[0]
        a[1] ----> [3, 4] <---- b[1]

        Total distinct list objects: 4

    Step 3:
        b[0][0] = 100

        Replaces the element at index 0 of the first
        nested list.

        Since the nested list is shared, the modification
        is reflected in both a and b.

        a[0] ----> [100, 2] <---- b[0]
        a[1] ----> [3, 4]   <---- b[1]

        Total distinct list objects: 4

    Step 4:
        b[1] = [200, 300]

        Creates a new nested list and replaces the
        reference stored at index 1 of the outer list b.

        Since the outer lists are independent, a[1]
        continues to reference the original nested list.

        a[0] ----> [100, 2] <---- b[0]
        a[1] ----> [3, 4]
        b[1] ----> [200, 300]

        Total distinct list objects: 5

Output Explanation:

    print(a)
        [[100, 2], [3, 4]]

    print(b)
        [[100, 2], [200, 300]]

    print(a == b)
        False, because the contents are different.

    print(a is b)
        False, because the outer lists are independent.

    print(a[0] is b[0])
        True, because the first nested list remains shared.

    print(a[1] is b[1])
        False, because the second nested list reference
        in b has been replaced.

Total Distinct List Objects:
    5

    Object 1: Outer list a
    Object 2: Outer list b
    Object 3: [100, 2]
    Object 4: [3, 4]
    Object 5: [200, 300]

Key Takeaways:
    - Shallow copy creates an independent outer list.
    - Nested mutable objects initially remain shared.
    - Index assignment replaces an existing element.
    - Index assignment does not insert an additional element.
    - Modifying a shared nested list affects both outer lists.
    - Replacing a nested list reference in an independent
      outer list does not affect the other outer list.
    - Mutation does not necessarily change object identity.

Common Mistakes:
    - Confusing index assignment with insert().
    - Assuming shallow copy creates independent nested lists.
    - Assuming mutation creates a new list object.
    - Confusing object equality with object identity.

Time Complexity:
    Shallow copy            : O(n)
    Nested index assignment : O(1)
    Outer index assignment  : O(1) for this example
    Identity comparison     : O(1)

Space Complexity:
    Shallow copy requires O(n) additional space for
    references in the new outer list.

Interview Answer:
    A shallow copy creates a new outer list while sharing
    references to nested objects.

    Modifying an element inside a shared nested list
    affects both outer lists without changing the identity
    of that nested list.

    However, replacing a nested list reference in one
    outer list does not affect the other outer list.
"""

a = [[1, 2], [3, 4]]
b = a.copy()

b[0][0] = 100
b[1] = [200, 300]

print(a)
print(b)
print(a == b)
print(a is b)
print(a[0] is b[0])
print(a[1] is b[1])



"""
Question 10: Object References Final Assessment

Difficulty:
    Intermediate

Topic:
    Shallow copy, mutation, index assignment,
    equality and object identity.

Objective:
    Validate understanding of shared nested objects
    and independent outer lists.

Questions:
    1. Predict all eight print statement outputs.
    2. Determine the total number of distinct list objects.
    3. Identify which nested list objects remain shared.
    4. Explain the effect of each modification.

Expected Output:
    [[10, 99], [60, 70]]
    [[10, 99], [30, 40, 50]]
    False
    False
    True
    True
    False
    False

Step-by-Step Explanation:

    Step 1:
        a = [[10, 20], [30, 40]]
        b = a.copy()

        Creates two independent outer lists that share
        the same nested list objects.

        a[0] ----> [10, 20] <---- b[0]
        a[1] ----> [30, 40] <---- b[1]

        Total distinct list objects: 4

    Step 2:
        a[0][1] = 99

        Replaces the element at index 1 of the first
        nested list.

        Since the nested list is shared, both a and b
        reflect the modification.

        a[0] ----> [10, 99] <---- b[0]
        a[1] ----> [30, 40] <---- b[1]

    Step 3:
        b[1].append(50)

        Appends 50 to the shared second nested list.
        Both a and b reflect the modification.

        a[0] ----> [10, 99]     <---- b[0]
        a[1] ----> [30, 40, 50] <---- b[1]

    Step 4:
        a[1] = [60, 70]

        Creates a new nested list and replaces the
        reference at index 1 in the outer list a.

        The outer list b continues to reference
        the original second nested list.

        a[0] ----> [10, 99] <---- b[0]

        a[1] ----> [60, 70]

        b[1] ----> [30, 40, 50]

Output Explanation:

    print(a)
        [[10, 99], [60, 70]]

    print(b)
        [[10, 99], [30, 40, 50]]

    print(a == b)
        False, because their contents differ.

    print(a is b)
        False, because they are independent outer lists.

    print(a[0] == b[0])
        True, because their contents are identical.

    print(a[0] is b[0])
        True, because they reference the same nested list.

    print(a[1] == b[1])
        False, because their contents differ.

    print(a[1] is b[1])
        False, because they reference different nested lists.

Total Distinct List Objects:
    5

    Object 1: Outer list a
    Object 2: Outer list b
    Object 3: [10, 99]
    Object 4: [30, 40, 50]
    Object 5: [60, 70]

Shared Nested Objects:
    Only the first nested list remains shared
    between a and b.

Key Takeaways:
    - Shallow copy creates an independent outer list.
    - Nested mutable objects initially remain shared.
    - Index assignment replaces an existing element.
    - append() modifies an existing list in place.
    - Mutation does not change the identity of a list.
    - Replacing a nested list reference does not modify
      the previously referenced nested list.
    - Equality compares values.
    - Identity compares whether two references point
      to the same object.

Common Mistakes:
    - Confusing index assignment with insertion.
    - Assuming shallow copy duplicates nested objects.
    - Assuming mutation creates a new list.
    - Confusing object equality with object identity.
    - Assuming replacing a nested reference affects
      both independent outer lists.

Time Complexity:
    Shallow copy            : O(n)
    Nested index assignment : O(1)
    Outer index assignment  : O(1) for this example
    append()                : Amortized O(1)
    Identity comparison     : O(1)
    Equality comparison     : Depends on the number
                              and structure of elements.

Space Complexity:
    Shallow copy requires O(n) additional space
    for references in the new outer list.

Interview Answer:
    In Python, a shallow copy creates a new outer object
    while retaining references to the original nested objects.

    Modifying a shared nested mutable object affects both
    outer objects.

    However, replacing a nested object reference in one
    outer object does not affect the other outer object,
    because their references are stored independently.
"""

a = [[10, 20], [30, 40]]
b = a.copy()

a[0][1] = 99
b[1].append(50)
a[1] = [60, 70]

print(a)
print(b)
print(a == b)
print(a is b)
print(a[0] == b[0])
print(a[0] is b[0])
print(a[1] == b[1])
print(a[1] is b[1])





