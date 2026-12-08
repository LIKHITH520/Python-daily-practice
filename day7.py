#function
def message():
    print("Hi welcome to python function")

message()

#Program 2: Function with Parameters
#Objective: To pass a value into a function using parameter

def student(name):
    print(f"Student name :{name}")

student("Likhith N B")

# Program 3: Function with Two Parameters
# Objective: To create a function that accepts two parameters and performs addition.

def add(a ,b):
    result_add = a+b
    print("result of adding two numbers : " , result_add)

add(5,6)

#Program 4: Function Using Return Statement
#Objective: To return a calculated value from a function.
def multiplications( a ,b):
    return a * b

result = multiplications(2 ,3 )
print("Result of multiplication of two numbers :"  ,result)


# Without using return function
def multiplication( a , b):
    result_mul = a * b
    print("Result of multiplication of two numbers : ", result_mul)

multiplication(2,4)

""" Output of all program """
# Hi welcome to python function
# Student name :Likhith N B
# result of adding two numbers :  11
# Result of multiplication of two numbers : 6
# Result of multiplication of two numbers :  8






