from random import randint

#var1 is a boolean variable
var1 = True

var2 = 5 / 2
print(var2)
print()

var2 = 2.5

var3 = '12' + '12'
print(var3)
print()

var4 = 12 + 12
print(var4)
print()

var5 = "Hello" + " Python"
print(var5)
print()


typecast_var = 13.35
typecast_var = int(typecast_var)
print(typecast_var)
print()

#swapping variables a and b without a temporary variable
a = 10
b = 20
a, b = b, a
print(a)
print()
print(b)

for i in range(5, 0, -1):
    print(i)
    print()


print(list(range(1, 5)))


count = 0
while count < 3:
    count += 1
    print(count)
    print()

    age = randint(1, 100)
    if age < 13 or age > 65:
        print(f"You qualify for a discount!\n")
    print()

    x = 10; y = 5; print(not (x > y and y == 5))
    print()


    if age < 18:
        if age < 13:
            print(f"You are a child.\n")
        else:
            print(f"You are a teenager.\n")

def add_numbers(a, b):
    return a + b
print(add_numbers(3, 4))
print()

sum_result = add_numbers(8, 12)
print(f"{sum_result}\n")

list1 = (1, 2, 3, 4, 5)
print(list1[0])
print()

dict1 = {}

set_from_list = set([1, 2, 2, 3, 4, 4, 4, 5])
print(f"{set_from_list}\n")

info = {}
info["city"] = "Paris"
print(f"{info}\n")