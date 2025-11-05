##### Name and Session: ___________

# 🐍 Python Q1 Review Project: Foundational Concepts

## Project Instructions
This project is designed to review and reinforce your understanding of core Python concepts across eight fundamental categories from Q1. 

This project will be out of 40 total points and your EBR score will be calculated as the equivalent percentage score. You will need to 
at times include images for this project in this markdown file and include those images in the folder called 'images' included with this 
project. I also encourage you to include any Python scripts you create for this project in the folder called 'src' also included with this project.

**You must answer all 40 questions (5 per category).**
**This project will be released on 11/3/25 and is due on 11/7/25**

## Big Ideas
* Components of a language
* Interpreted and compiled languages
* Primitive datatypes
* Variables and literals
* Loops and iteration
* Conditional expressions
* Functions and scope
* Collections
&nbsp;
### **A. Components of a Language (5 Questions)**

##### A1. List the (4) main components of a language:
*syntax*
*data structures*
*control structures*
*Variables*

##### A2. Define each of the (4) components identified above in your own words:
* ***syntax*** -->the grammar rules which code must be in to work correctly
* ***data structures*** --> the way of organizing and processign data
* ***Control structures*** --> statements that control the flow of execution in a program
* ***Variables*** --> named memory locations used to store values

##### A3. What is the difference between syntax and semantics?
* Syntax is the order in which operations must happen for them to be correct
* Semantics are the meaning of the code

##### A4. List (3) legal identifier names and (3) illegal identifier names below:
*Legal*
*var1
*var2
*var3

*Illegal*
*print
*True
*False

##### A5. Explain the difference between the assignment operator and the equivalency operator and identify both:
* The assignment operator is ***used to assign a value to a variable*** and is represented by =
* The equivalency operator is ***used to check if two things are equal*** and is represented by ==

&nbsp;
### **B. Interpreted and Compiled Languages (5 Questions)**

##### B1. Python is an interpreted language. Briefly explain the difference between an interpreted and a compiled language.
* An interpreted language is ***a programming language that is executed directly by the interpreter.***
* A compiled language is ***a programming language whose source code is translated into machine code by a compiler before the program is executed without needing to be compiled.***

##### B2. Describe one advantage of using an interpreted language.
* One advantage of using an interpreted language would be ***being able to be executed instantly after being written***

##### B3. What is source code and what is machine code? How does the compiler and interpreter produce machine code from source code?
* Machine code is ***binary that a computers CPU can execute***
* Source code is ***code typed by the coder***

* The interpreter produces machine code from source code by ***converting it line by line and executing it after each line, translating it***
* The compiler produces machine code from source code by ***parsing***

##### B4. Name one popular compiled and one popular interpreted language
* A popular compiled language would be ***C++***
* A popular interpreted language would be ***Python***

##### B5. If a compiled program has an error, when is the error usually found? If an interpreted program has an error, when is the error usually found?
* Compiled --> ***Syntax***
* Interpreted --> ***Runtime***

&nbsp;
### **C. Primitive Datatypes (5 Questions)**

##### C1. What are the primitive datatypes available in Python?
* The primitive datatypes available in Python are ***Float, Int, Bool, Str, None***

##### C2. What is a boolean datatype? Include a code snippet using a boolean in a comparison statement:
* A boolean datatype is ***either a true or a False***
* *Include your code snippet here*
```python
var1 = True
```

##### C3. What is the output of `5 / 2`? What do you notice about the datatypes of the numerator and denominator and the datatype of the output?
* The result is ***2.5***
* I notice that ***The datatype is a float***

##### C4. Print the result of `'12' + '12'` and then print the result of `12 + 12`. What do you notice and why is this occuring?
* `'12' + '12'` --> ***1212*** because ***It's a string so it just places them next to eachother***
* `12 + 12` --> ***24*** ***because It's an interger***

##### C5. What is the process of **string concatenation**? Write a code example that uses the `+` operator to combine the string `"Hello"` and `" Python"`.
* String concatenation is ***Hello Python***
* *(Include your code snippet here)*
```python
var5 = "Hello" + " Python"
print(var5)
```

&nbsp;
### **D. Variables and Literals (5 Questions)**

##### D1. Include a code snippet of assigning an integer literal value to a variable named 'num'
* 

##### D2. Explain the difference between a **variable** and a **literal**.
* A variable is a ***user defined definition of somehting stores memory***
* A literal is ***the information stored within a variable***

##### D3. What is the process of **type casting** (or type conversion)? Include a code example of converting an integer to a float.
* Type casting is ***the act of changing the type of the literal inside of a variable***
* *Include your code snippet here*
```python
typecast_var = 10.35
typecast_var = int(typecast_var)
print(typecast_var)
```

##### D4. Write the code to swap the values of two variables, `a` (initially 10) and `b` (initially 20), **without** using a third temporary variable.
* *Include your code snippet here*
```python
a = 10
b = 20
a, b = b, a
```

##### D5. What is stored in the variable `total` after the following code runs?
total = 10
total = total + 5
total *= 2
`30`


&nbsp;
### **E. Loops and Iteration (5 Questions)**

##### E1. Explain the difference between a **`for` loop** and a **`while` loop**.
* A for loop is ***A loop that is commonly used to find certain numbers in a variable from a list, tuple, etc.***
* A while loop is ***A loop that doesn't stop until a certain  condition is met***

##### E2. Write a `for` loop that iterates from the number 5 down to 1 (inclusive) and prints each number.
*Include your code snippet here*
```python
for i in range(5, 0, -1):
    print(i)
```

##### E3. What is the purpose of the **`range()`** function, and what would the output of `list(range(1, 5))` be?
* The purpose of range() is ***to find intergers in a range specified in the function***
* The output of list(range(1, 5)) is `[1, 2, 3, 4]`

##### E4. Explain the difference between the **`break`** statement and the **`continue`** statement within a loop.
* `break` is used to ***Break out of a loop/ end the loop***
* `continue` is used to  ***Continue within a loop in a different section of the loop***

##### E5. Write a `while` loop that takes a variable `count` initialized to 0 and adds 1 to it until `count` equals 3.
*Include your code snippet here*
```python
count = 0
while count < 3:
    count += 1
    print(count)
    print()
```

&nbsp;
### **F. Conditional Expressions (5 Questions)**

##### F1. What is the purpose of an **`if-elif-else`** block?
* The purpose of an `if-elif-else` block is ***If you have multiple things you need to check for in short sucession ***

##### F2. Use a single `if` statement to check if a variable `age` is **less than 13** **OR** **greater than 65**.
*Include your code snippet here*
```python
    age = randint(1, 100)
    if age < 13 or age > 65:
        print("You qualify for a discount!")
    print()
```

##### F3. Explain the term **Boolean Expression**.
* A Boolean Expression is ***any expression that evaluates to a boolean value***

##### F4. Predict the output of this code snippet and explain why: `x = 10; y = 5; print(not (x > y and y == 5))`
* The output will be ***False***
* Explanation: ***because its checking to see if its not greater than x and y is equal to 5 and if so it will either return true or false***

##### F5. What is **nested conditional logic**? Provide a short example of when you might use it.
* Nested conditional logic is ***Conditional logic within condition logic***
* Example:
```python
if age < 18:
    if age < 13:
        print("You are a child.")
    else:
        print("You are a teenager.")
```

&nbsp;
### **G. Functions and Scope (5 Questions)**

##### G1. What is the syntax for defining a function in Python? Include all necessary components (keyword, name, parentheses, colon).
* The syntax for defining a function is ***name, assignment operator, value***

##### G2. Define a function called `add_numbers` that takes two parameters, `a` and `b`, and uses the **`return`** statement to send their sum back to the caller.
*Include your code snippet here*
```python
def add_numbers(a, b):
    return a + b
```

##### G3. What is the difference between a function that **returns** a value and a function that simply **prints** a value?
* A function that returns a value ***Sets the entire function to be that answer***
* A function that prints a value ***Sends out an answer that does not change the function***

##### G4. Explain the difference between **local scope** and **global scope** in Python.
* Local scope refers to ***Anything defined inside of a function***
* Global scope refers to ***Anything defined outside of a function***

##### G5. Write the code to **call** the `add_numbers` function from QG2 with the numbers 8 and 12, and store the result in a new variable called `sum_result`.
*Include your code snippet here*
```python
sum_result = add_numbers(8, 12)
print(f"{sum_result}\n")
```


&nbsp;
### **H. Collections (5 Questions)**

##### H1. What is a **list**, and how do you access the element at index 0?
* A list is ***A list of a datatype***
* You access the element at index 0 by 
```py
list1 = (1, 2, 3, 4, 5)
print(List1[0])
```

##### H2. What is the primary difference between a **list** and a **tuple**?
* A list is ***a muteable list of datatypes***
* A tuple is ***An immutable list of datatypes***

##### H3. How are **dictionaries** different from lists and tuples? Include the syntax for creating an empty dictionary.
* Dictionaries are different because ***They store data as key-value pairs***
* The syntax for an empty dictionary is:
```py
dict1 = {}
```

##### H4. List the primary purpose of a **Set** and write the code to create a set from the following list: `[1, 2, 2, 3, 4, 4, 4, 5]`
* The primary purpose of a Set is ***to store unique and unordered elements***
* *Include your code snippet here*
```py
set_from_list = set([1, 2, 2, 3, 4, 4, 4, 5])
print(set_from_list)
```

##### H5. Write the code to add the key-value pair `"city": "Paris"` to a dictionary named `info` that already exists.
*Include your code snippet here*
```py
info = {}
info["city"] = "Paris"
print(f"{info}\n")
```
&nbsp;
#### **--END OF PROJECT--** 


###### (all source code is located in the file named Q1_Review_src.py)
