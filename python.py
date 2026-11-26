# Naming convention
# 1. Variable names shouldn't be a reserved keyword
# 2. Variables shouldn't start with numbers
# 3. Variable should make use of the snake 
# case naming convention (eg: user_name)
# 4. A variable name shouldn't be started with a 
# special character, but can start with an 
# underscore or a letter


# Bad variable names
# 90user, &user_name, Name, print, etc.

# Good variable names
# user, user_name, _name, _user_name_994_user.

# Same name, different memory
# Name, name, NaMe 

# name = "Boye"
# Name = "Boy"
# NaMe = "Boy"
# print(name) # Boye

# Basic data types
# int: whole numbers 0, 7, 1000
# float: decimals 9.0, 15.012, 0.00
# str: texts "Dog", 'dog%%', "$moneY"
# Bool/Boolean: True or False


# type conversion
print(int("45")) # 45
print(float("35")) # 35.0
print(str(12)) # '12'
print(bool("")) # False

# String concatenation
name = "Dave"
user_name = 'Code'
age = 30
print(5 + 5) # 10
print("5" + "5") #55


print(name + user_name)
print(name , str(age))


# f string f"value"  or f'value'
# formatted string literals: this is the process of
# embedding variables and expressions inside a string.

print(f"My name is {name}'s {user_name} and I am {age} years old. My brother is {2 * 18} years old.")


# condition
# A True or False statement

# what is the difference between = and ==
# the single equality sign is the assignment operator, 
# while the double equlity sign is the comparison operator.

# statements (if, elif, and else)
qty = 101

if qty < 0:
    print("Invalid quantity amount")
elif qty == 0:
    print("Out of stock")
elif qty <= 5:
    print("Low stock")
elif qty > 5 and qty < 10:
    print("Low, but in stock")
elif qty > 10 and qty < 20:
    print("In stock")
elif qty != 100 and qty < 100:
    print("Enough, but needs restock")
else:
    print("Over stocked")

if isinstance(name, str):
    print(f'{name} well done. You are a string')
else:
    print(f'{name}, you are not a string')

# comparison operators
# == checks if the value of the left hand side is equal to the value 
# of the right hand side.

# <= checks if the value of the left hand side is less than or 
# equal to the value of the right hand side.

# >= checks if the value of the left hand side is greater than or 
# equal to the value of the right hand side.

# != checks if the value of the left hand side is not 
# equal to the value of the right hand side.

# < checks if the value of the left hand side is less than
# the value of the right hand side.

# > checks if the value of the left hand side is greater than
# the value of the right hand side.