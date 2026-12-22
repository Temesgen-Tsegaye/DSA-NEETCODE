# **Python Fundamentals – Quick Reference Notes**

## **1. Basic Syntax**

### **Multiple Assignment**

```
x, y = 8, "abc"
```

Assign multiple variables in one statement.

### **Conditional Statements and Loops**

- `if`, `elif`, `else`, and `while` do not require braces `{}`.
- Python uses indentation to define code blocks.
- Logical operators use literal words instead of symbols:
  - `and` instead of `&&`
  - `or` instead of `||`
  - `not` instead of `!`

### **Division**

Division always returns a decimal (`float`).

```
result = 10 / 2  # 5.0integer_result = int(result)  # 5
```

## **2. Loops – Range**

`range()` generates a sequence of integers.

```
range(a, b)
```

- Starts at `a`.
- Ends at `b - 1`.

```
range(a)
```

- Starts at `0`.
- Ends at `a - 1`.

### **Reverse Range**

```
range(D, A, -1)
```

Starts at `D` and counts down to `A + 1`.

### **Range with Steps**

```
range(a, z, 6)
```

The third argument specifies the jump (step size).

## **3. Modulo Operator**

The modulo operator `%` behaves differently for negative numbers compared with some other programming languages.

```
10 % 3    # 1-10 % 3   # 2
```

To get the mathematical floating-point remainder with the sign of the dividend, use:

```
import mathmath.fmod(-10, 3)  # -1.0
```

## **4. Math Helpers**

```
import mathmath.floor(3.8)  # 3math.ceil(3.2)   # 4math.sqrt(16)    # 4.0math.pow(2, 3)   # 8.0
```

- `floor()`: Rounds down.
- `ceil()`: Rounds up.
- `sqrt()`: Calculates square root.
- `pow()`: Calculates a number raised to a power.

### **Infinity**

```
float("inf")    # Positive infinityfloat("-inf")   # Negative infinity
```

# **5. Arrays / Lists**

Python uses lists as its dynamic array structure.

```
arr = [1, 2, 3, 4]
```

### **Common Operations**

| Operation              | Description         | Time Complexity |
| ---------------------- | ------------------- | --------------- |
| `append(value)`        | Add to the end      | O(1) amortized  |
| `pop()`                | Remove last element | O(1)            |
| `insert(index, value)` | Insert at index     | O(n)            |
| `len(arr)`             | Get length          | O(1)            |
| `arr[index] = value`   | Update element      | O(1)            |

### **Insert**

```
arr.insert(1, 6)
```

Inserts `6` at index `1`, shifting subsequent elements to the right.

### **Indexing**

```
arr = [10, 20, 30, 40]arr[2]   # 30arr[-1]  # 40 (last element)arr[-2]  # 30arr[-3]  # 20
```

### **Slicing**

```
arr[start_index:end_index]
```

Returns elements from `start_index` to `end_index - 1`.

```
arr = [10, 20, 30, 40, 50]arr[1:4]  # [20, 30, 40]
```

### **Unpacking**

```
a, b, c = [1, 4, 9]
```

Assigns each list element to its corresponding variable.

The number of variables must match the number of elements.

### **Iterating Over Lists**

**1. Using indexes**

```
for i in range(len(arr)):    print(arr[i])
```

**2. Using values**

```
for i in arr:    print(i)
```

**3. Using both index and value**

```
for i, value in enumerate(arr):    print(i)    print(value)
```

### **Zip – Iterating Over Multiple Lists**

`zip()` allows you to iterate over multiple lists simultaneously, pairing elements at the same index.

```
num1 = [1, 2, 3]num2 = [2, 4, 6]for n1, n2 in zip(num1, num2):    print(n1, n2)
```

### **Reversing**

```
arr.reverse()
```

Reverses the original list.

### **Sorting**

```
arr.sort()
```

Sorts in ascending order.

```
arr.sort(reverse=True)
```

Sorts in descending order.

Strings are sorted alphabetically (based on character values).

### **Custom Sorting with Lambda**

Use the `key` parameter to specify the value used for sorting.

Example: Sort strings by their length.

```
arr = ["apple", "hi", "banana", "cat"]arr.sort(key=lambda x: len(x))
```

# **6. List Comprehension**

A shorter way to construct lists using expressions and loops.

```
arr = [i for i in range(10)]
```

You can use any expression:

```
arr = [i * i for i in range(10)]
```

### **Nested Lists**

```
arr = [[0] * 4 for i in range(10)]
```

Creates 10 nested lists, each containing four zeros.

Result:

```
[    [0, 0, 0, 0],    [0, 0, 0, 0],    # ... 10 lists total]
```

**Important: Avoid this alternative when creating independent nested lists.**

```
arr = [[0] * 4] * 10
```

All 10 elements reference the same inner list in memory. Modifying one inner list will affect all the others.

Use list comprehension to create independent inner lists.

# **7. Strings**

Strings follow many of the same indexing and slicing rules as lists.

```
some_str = "abc"some_str[0]   # "a"some_str[-1]  # "c"some_str[0:2] # "ab"
```

### **Strings Are Immutable**

You cannot modify individual characters.

```
some_str = "abc"some_str[1] = "l"  # Invalid
```

Concatenation creates a new string and assigns it back to the variable.

```
some_str += "def"
```

### **Type Conversion**

```
int("123")  # String to integerstr(123)    # Integer to string
```

### **ASCII Value**

Use `ord()` to get the numeric character value.

```
ord("A")  # 65
```

### **Joining Strings –&#x20;**`join()`

`join()` combines multiple strings from an iterable into one string.

```
string_arr = ["ab", "cd", "ef"]concated_str = "".join(string_arr)# "abcdef"
```

You can also specify a separator:

```
string_arr = ["ab", "cd", "ef"]result = "-".join(string_arr)# "ab-cd-ef"
```

The string before `.join()` is the separator.

### **Splitting Strings –&#x20;**`split()`

`split()` divides a string into a list of smaller strings using a separator.

```
some_str = "ab cd ef"result = some_str.split()# ["ab", "cd", "ef"]
```

Using a custom separator:

```
some_str = "ab,cd,ef"result = some_str.split(",")# ["ab", "cd", "ef"]
```

# **8. Queues**

### **Deque**

# **9. Hash Set**

Hash sets store unique values without duplicates.

- Searching: O(1) average.
- Insertion: O(1) average.
- Deletion: O(1) average.
- No duplicate values.

### **Creating a Set**

```
hash_set = set()
```

### **Adding Elements**

```
hash_set.add(1)
```

### **Length**

```
len(hash_set)
```

### **Checking Existence**

```
print(1 in hash_set)  # True
```

### **Creating from a List**

```
some_hash_set = set([1, 2, 4])
```

### **Set Comprehension**

```
hash_set_x = {i * i for i in range(6)}
```

Result:

```
{0, 1, 4, 9, 16, 25}
```

# **10. Hash Map (Dictionary)**

Python dictionaries are equivalent to objects or hash maps in TypeScript/JavaScript.

### **Creating a Dictionary**

```
hash_map = {}
```

### **Adding and Updating Values**

```
hash_map["key"] = "value"
```

### **Length**

```
len(hash_map)
```

Returns the number of keys.

### **Removing a Key**

```
hash_map.pop("key")
```

### **Checking Key Existence**

```
print("some_key" in hash_map)  # Boolean
```

### **Literal Assignment**

```
map_x = {    "user1": 20,    "user2": 66}
```

### **Dictionary Comprehension**

```
dict_constructed = {    i: i * i for i in range(10)}
```

Creates keys using `i` and assigns their squares as values.

### **Iterating Over Dictionaries**

**1. Iterate over keys**

```
for key in hash_map:    print(key)    print(hash_map[key])
```

**2. Iterate over values**

```
for value in hash_map.values():    print(value)
```

**3. Iterate over keys and values**

```
for key, value in hash_map.items():    print(key, value)
```

# **11. Tuples**

Tuples are similar to lists, but they are immutable.

```
tup = (1, 2, 3, 5)
```

- Elements cannot be reassigned.
- Can be used as dictionary keys because tuples are hashable when all their elements are hashable.

# **12. Heaps**

# **13. Functions**

Functions are reusable blocks of code defined using the `def` keyword.

### **Basic Function**

```
def add(a, b):    return a + bresult = add(5, 3)print(result)  # 8
```

- `def`: Defines a function.
- `a, b`: Parameters.
- `return`: Sends a result back to the caller.

### **Default Parameters**

Parameters can have default values.

```
def greet(name="User"):    return f"Hello {name}"greet()          # Hello Usergreet("David")   # Hello David
```

### **Nested Functions**

A function can be defined inside another function.

```
def outer():    def inner():        print("Inside inner function")    inner()outer()
```

The inner function can access variables from its enclosing function.

### **Spread Arguments (**`*args`**&#x20;and&#x20;**`**kwargs`**)**

**1.&#x20;**`*args`**&#x20;– Multiple positional arguments**

Allows a function to receive an arbitrary number of positional arguments.

```
def add(*args):    return sum(args)print(add(1, 2, 3, 4))  # 10
```

**2.&#x20;**`**kwargs`**&#x20;– Multiple keyword arguments**

Allows a function to receive an arbitrary number of named arguments.

```
def user_info(**kwargs):    print(kwargs)user_info(name="John", age=25)
```

Result:

```
{"name": "John", "age": 25}
```

### **Nonlocal**

`nonlocal` allows a nested function to modify a variable belonging to its enclosing function.

```
def outer():    x = 10    def inner():        nonlocal x        x = 20    inner()    print(x)outer()  # 20
```

### **Pass by Value and Reference**

Python passes object references to functions (often described as *pass by assignment*).

```
def modify_list(arr):    arr.append(4)numbers = [1, 2, 3]modify_list(numbers)print(numbers)  # [1, 2, 3, 4]
```

Modifying a mutable object inside a function can affect the original object.

Reassigning the parameter itself does not reassign the caller's variable.

```
def modify(x):    x = 100number = 10modify(number)print(number)  # 10
```