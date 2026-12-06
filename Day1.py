# 1 commend
from multiprocessing.connection import WELCOME

name = "Likhith"
age1 = 23
# print the details
print(name)
print(age1)

# 2. Indentation in Python ":" 
age = 19

if age >= 18:
    print("you are eligible for vote")
    print("you are an adult")

    print("program completed")


# Calculate the approximate year of birth
age = int(input("Enter you age : "))
birth_year = 2026-age
print("Your approximate birth year is " , birth_year )

"""Day 1 Homework
Without copying the examples, write these programs:
1. Accept your name and display a welcome message.
2. Accept two numbers and calculate their multiplication.
3. Accept your name, age and CGPA and display all three."""

# 1.  Accept your name and display a welcome message.
name = input("Enter your name : ")
print("WELCOME Mr " , name  )

# 2. Accept two numbers and calculate their multiplication.
number1 = int(input("Enter the number1 : "))
number2 = int(input("Enter the number2 : "))

print("The multiplication of two number is : " , number1 * number2)

#3 Accept your name, age and CGPA and display all three.

print("Welcome to collage ERP portal , please fill you details ")
name_of_candidate = input("Enter your name : ")
age_of_candidate = int(input("Enter your age : "))
CGPA = float(input("Enter your CGPA"))

print ( "Name of candidate : ",name_of_candidate , "\nAge of candidate : ", age_of_candidate, "\ncandidate CGPA :" , CGPA )
#remenber formated string
print ( f" Nane of candidate : {name_of_candidate}\nAge of candidate : {age_of_candidate}\ncandidate CGPA : {CGPA} " )

