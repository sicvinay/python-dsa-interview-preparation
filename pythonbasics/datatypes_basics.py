"""
Question 11: Python Built-in Data Types

Difficulty:
    Beginner

Topic:
    Python built-in data types and type identification.

Objective:
    Understand how Python identifies the data type
    of different objects.

Questions:
    1. Predict all ten print statement outputs.
    2. Identify which objects are mutable.
    3. Identify which objects are immutable.
    4. Explain whether Python requires explicit
       data type declarations.

Expected Output:
    <class 'int'>
    <class 'float'>
    <class 'str'>
    <class 'bool'>
    <class 'NoneType'>
    <class 'list'>
    <class 'int'>
    <class 'tuple'>
    <class 'set'>
    <class 'dict'>

Explanation:

    a = 10
        Integer (int).
        Represents a whole number.

    b = 10.0
        Floating-point number (float).
        Represents a number with a fractional component
        or floating-point representation.

    c = "10"
        String (str).
        Represents textual data, even though the
        characters are numeric.

    d = True
        Boolean (bool).
        Represents True or False.

    e = None
        NoneType.
        None represents the absence of a value.

    f = [10]
        List (list).
        An ordered, mutable collection.

    g = (10)
        Integer (int).
        Parentheses alone do not create a tuple.

    h = (10,)
        Tuple (tuple).
        The trailing comma creates a single-element tuple.

    i = {10}
        Set (set).
        A mutable collection of unique elements.

    j = {}
        Dictionary (dict).
        An empty collection of key-value pairs.

Mutable Objects:
    f = [10]       # list
    i = {10}       # set
    j = {}         # dict

Immutable Objects:
    a = 10         # int
    b = 10.0       # float
    c = "10"       # str
    d = True       # bool
    e = None       # NoneType
    g = (10)       # int
    h = (10,)      # tuple

Important Examples:

    Empty list:
        []

    Empty tuple:
        ()

    Empty dictionary:
        {}

    Empty set:
        set()

    Single-element tuple:
        (10,)

    Single-element set:
        {10}

Dynamic Typing:
    Python is a dynamically typed language.

    Explicit data type declarations are not mandatory.
    The type belongs to the object, not the variable.

    Example:
        x = 10
        x = "Python"
        x = [10, 20]

    The variable x can reference objects of different
    types during program execution.

Key Takeaways:
    - type() returns the type of an object.
    - Python data type names are case-sensitive.
    - Parentheses alone do not create a tuple.
    - A comma creates a single-element tuple.
    - Empty curly braces create a dictionary.
    - Use set() to create an empty set.
    - None is an object of type NoneType.
    - Python supports dynamic typing.

Common Mistakes:
    - Using string instead of str.
    - Using Boolean instead of bool.
    - Confusing None with NoneType.
    - Assuming (10) creates a tuple.
    - Assuming {} creates an empty set.
    - Assuming variables have permanently fixed types.

Interview Question:
    Is Python a statically typed or dynamically typed
    programming language?

Interview Answer:
    Python is a dynamically typed programming language.
    We do not need to explicitly declare variable types.
    Objects have types, and variables can reference
    objects of different types during execution.
"""

a = 10
b = 10.0
c = "10"
d = True
e = None
f = [10]
g = (10)
h = (10,)
i = {10}
j = {}

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type(f))
print(type(g))
print(type(h))
print(type(i))
print(type(j))


"""
Question 12: type() vs isinstance()

Difficulty:
    Intermediate

Topic:
    Type checking, isinstance() and inheritance.

Objective:
    Understand the difference between exact type checking
    and checking whether an object is an instance of a class.

Questions:
    1. Predict all ten print statement outputs.
    2. Explain the difference between type() and isinstance().
    3. Explain the relationship between bool and int in Python.
    4. Explain whether isinstance() can check multiple types.

Expected Output:
    True
    True
    True
    False
    True
    False
    True
    True
    False
    True

Syntax:

    type(object)

    isinstance(object, classinfo)

    isinstance(object, (type1, type2, ...))

Explanation:

    a = 10
        Integer object.

    b = True
        Boolean object.

    c = 10.0
        Floating-point object.

    d = "10"
        String object.

    1. type(a) == int
       True, because the exact type of a is int.

    2. isinstance(a, int)
       True, because a is an instance of int.

    3. type(b) == bool
       True, because the exact type of b is bool.

    4. type(b) == int
       False, because the exact type of b is bool,
       not int.

    5. isinstance(b, int)
       True, because bool is a subclass of int.

    6. isinstance(c, int)
       False, because float is not a subclass of int.

    7. isinstance(c, float)
       True, because c is an instance of float.

    8. isinstance(d, str)
       True, because d is an instance of str.

    9. isinstance(d, (int, float))
       False, because d is neither an integer nor
       a floating-point object.

    10. isinstance(c, (int, float))
        True, because c is a floating-point object.

Inheritance Relationship:

           object
              |
             int
              |
             bool

    bool inherits from int.

    True behaves like 1 in integer arithmetic.
    False behaves like 0 in integer arithmetic.

Difference Between type() and isinstance():

    type():
        - Returns the exact type of an object.
        - Returns a type object.
        - Exact type comparison does not consider
          inheritance.

    isinstance():
        - Checks whether an object is an instance
          of a specified class or its subclasses.
        - Returns True or False.
        - Supports checking multiple types using a tuple.

Multiple Type Checking:

    isinstance(a, (int, float))

    Equivalent to:

    isinstance(a, int) or isinstance(a, float)

Additional Built-in Function:

    issubclass(class, classinfo)

    Checks whether a class is a subclass of another class.

    issubclass(bool, int)  # True
    issubclass(int, bool)  # False

Practical QA Automation Example:

    response = {
        "employee_id": 101,
        "username": "Vinay",
        "is_active": True
    }

    assert type(response["employee_id"]) == int
    assert isinstance(response["username"], str)
    assert isinstance(response["is_active"], bool)

    Note:
        Exact type checking is useful for employee_id
        when Boolean values must not be accepted as integers.

Key Takeaways:
    - type() returns the exact type of an object.
    - isinstance() returns a Boolean value.
    - isinstance() considers inheritance.
    - isinstance() supports multiple types.
    - bool is a subclass of int.
    - float is not a subclass of int.
    - Numeric strings are still strings.

Common Mistakes:
    - Assuming type() and isinstance() behave identically.
    - Assuming isinstance(True, int) returns False.
    - Passing data type names as strings.
    - Passing multiple types as separate arguments.

Interview Question:
    What is the difference between type() and isinstance()
    in Python?

Interview Answer:
    The type() function returns the exact type of an object,
    whereas isinstance() checks whether an object belongs
    to a specified class or any of its subclasses.

    isinstance() also supports checking multiple types
    by passing them as a tuple.

    For example, isinstance(True, int) returns True
    because bool is a subclass of int, whereas
    type(True) == int returns False.
"""

a = 10
b = True
c = 10.0
d = "10"

print(type(a) == int)
print(isinstance(a, int))

print(type(b) == bool)
print(type(b) == int)
print(isinstance(b, int))

print(isinstance(c, int))
print(isinstance(c, float))

print(isinstance(d, str))
print(isinstance(d, (int, float)))
print(isinstance(c, (int, float)))


"""
Question 13: Implicit Type Conversion

Difficulty:
    Beginner

Topic:
    Automatic type conversion and numeric operations.

Objective:
    Understand how Python handles arithmetic operations
    involving different data types.

Questions:
    1. Predict all twelve print statement outputs.
    2. Explain implicit type conversion.
    3. Explain whether implicit conversion changes
       the original variables.
    4. Identify which operations produce floating-point
       results.

Expected Output:
    12.5
    <class 'float'>
    11
    <class 'int'>
    3.5
    <class 'float'>
    1
    <class 'int'>
    <class 'int'>
    <class 'float'>
    <class 'bool'>
    <class 'bool'>

Definition:
    Implicit type conversion is the automatic conversion
    of compatible data types by Python during an operation,
    without requiring explicit conversion by the programmer.

Explanation:

    a = 10
        Integer object.

    b = 2.5
        Floating-point object.

    c = True
        Boolean object.

    d = False
        Boolean object.

    result1 = a + b
        10 + 2.5
        Result: 12.5
        Type: float

        Python performs floating-point arithmetic when
        adding an integer and a float.

    result2 = a + c
        10 + True
        10 + 1
        Result: 11
        Type: int

        True behaves like 1 in integer arithmetic.

    result3 = b + c
        2.5 + True
        2.5 + 1
        Result: 3.5
        Type: float

        Adding a float and a Boolean produces a float.

    result4 = c + d
        True + False
        1 + 0
        Result: 1
        Type: int

        Arithmetic addition of Boolean values produces
        an integer result.

Original Variable Types:

    type(a) -> int
    type(b) -> float
    type(c) -> bool
    type(d) -> bool

    Implicit conversion does not change the types
    of the original objects or reassign the variables.

Numeric Addition Rules:

    int   + int   -> int
    int   + float -> float
    float + float -> float
    int   + bool  -> int
    float + bool  -> float
    bool  + bool  -> int

Unsupported Implicit Conversion:

    a = 10
    b = "20"

    print(a + b)

    Raises TypeError because Python does not automatically
    convert numeric strings into integers for addition.

Key Takeaways:
    - Implicit conversion happens automatically.
    - Python supports mixed numeric arithmetic.
    - True behaves like 1 in numeric operations.
    - False behaves like 0 in numeric operations.
    - Adding an integer and a float produces a float.
    - Original variables retain their types.
    - Not all data types support implicit conversion.

Common Mistakes:
    - Assuming Boolean addition returns a Boolean.
    - Assuming implicit conversion changes original variables.
    - Assuming Python automatically converts numeric strings.
    - Confusing implicit conversion with explicit conversion.

Interview Question:
    What is implicit type conversion in Python?

Interview Answer:
    Implicit type conversion is the automatic conversion
    of compatible data types by Python during operations.

    For example, when an integer is added to a float,
    Python performs floating-point arithmetic and returns
    a float result without requiring manual conversion.

    However, incompatible operations, such as adding an
    integer and a string, raise a TypeError.
"""

a = 10
b = 2.5
c = True
d = False

result1 = a + b
result2 = a + c
result3 = b + c
result4 = c + d

print(result1)
print(type(result1))

print(result2)
print(type(result2))

print(result3)
print(type(result3))

print(result4)
print(type(result4))

print(type(a))
print(type(b))
print(type(c))
print(type(d))



"""
Question 14: Explicit Type Conversion

Difficulty:
    Beginner

Topic:
    Type casting and built-in conversion functions.

Objective:
    Understand how to explicitly convert values between
    integer, float and string data types.

Questions:
    1. Predict all twelve print statement outputs.
    2. Explain the difference between implicit and
       explicit type conversion.
    3. Explain whether int() rounds or truncates
       floating-point numbers.
    4. Explain whether type conversion changes the
       original variable's type.

Expected Output:
    25
    <class 'int'>
    10.0
    <class 'float'>
    15
    <class 'int'>
    -15
    <class 'int'>
    10
    <class 'str'>
    <class 'str'>
    <class 'float'>

Definition:
    Explicit type conversion is the process of deliberately
    converting a value from one data type to another using
    conversion functions.

    It is also commonly known as type casting.

Explanation:

    a = "25"
        String object.

    b = 10
        Integer object.

    c = 15.9
        Floating-point object.

    d = -15.9
        Negative floating-point object.

    result1 = int(a)
        Converts the numeric string "25" into an integer.

        Value: 25
        Type: int

    result2 = float(b)
        Converts the integer 10 into a float.

        Value: 10.0
        Type: float

    result3 = int(c)
        Converts 15.9 into an integer by truncating
        the fractional part towards zero.

        Value: 15
        Type: int

    result4 = int(d)
        Converts -15.9 into an integer by truncating
        the fractional part towards zero.

        Value: -15
        Type: int

    result5 = str(b)
        Converts the integer 10 into a string.

        Value: "10"
        Type: str

        Note:
            print() displays the string without quotes.

Original Variable Types:

    type(a) -> str
    type(c) -> float

    Conversion does not modify the original objects
    or reassign the original variables.

Common Conversion Functions:

    int()   : Converts compatible values to integers.
    float() : Converts compatible values to floats.
    str()   : Converts objects to strings.
    bool()  : Converts values to Boolean values.
    list()  : Creates a list from an iterable.
    tuple() : Creates a tuple from an iterable.
    set()   : Creates a set from an iterable.
    dict()  : Creates a dictionary from compatible input.

Truncation vs Rounding:

    int(15.9)    -> 15
    int(-15.9)   -> -15

    round(15.9)  -> 16
    round(-15.9) -> -16

    int() truncates towards zero.
    round() rounds to the nearest integer when no
    precision argument is supplied.

Implicit vs Explicit Conversion:

    Implicit Conversion:
        Python automatically handles compatible types.

        Example:
            10 + 2.5
            Result: 12.5

    Explicit Conversion:
        The programmer deliberately requests conversion.

        Example:
            int("25")
            Result: 25

Practical QA Automation Example:

    response = {
        "record_count": "100"
    }

    expected_count = 100
    actual_count = int(response["record_count"])

    assert actual_count == expected_count

    Note:
        If the API contract requires an integer,
        validate the original type before converting.
        Otherwise, conversion could hide a defect.

Key Takeaways:
    - Explicit conversion is requested by the programmer.
    - int() truncates rather than rounds.
    - Negative numbers are also truncated towards zero.
    - str() converts values into strings.
    - print() displays strings without quotation marks.
    - Conversion does not modify original variables
      unless the result is assigned back to them.
    - Invalid conversions can raise exceptions.

Common Mistakes:
    - Assuming int(15.9) returns 16.
    - Assuming int(-15.9) returns -16.
    - Assuming conversion changes the original variable.
    - Confusing numeric strings with integers.
    - Assuming every string can be converted to an integer.

Interview Question:
    What is the difference between implicit and explicit
    type conversion in Python?

Interview Answer:
    Implicit type conversion happens automatically when
    Python performs operations involving compatible types.

    Explicit type conversion is performed deliberately
    by the programmer using functions such as int(),
    float() and str().

    For example, adding an integer to a float produces
    a float through implicit conversion, whereas int("25")
    explicitly converts a string into an integer.
"""

a = "25"
b = 10
c = 15.9
d = -15.9

result1 = int(a)
result2 = float(b)
result3 = int(c)
result4 = int(d)
result5 = str(b)

print(result1)
print(type(result1))

print(result2)
print(type(result2))

print(result3)
print(type(result3))

print(result4)
print(type(result4))

print(result5)
print(type(result5))

print(type(a))
print(type(c))





