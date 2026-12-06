number = int(input("Enter the number : "))
if number % 2 == 0:
    print(f" Even number ")
else:
    print(f" Even number")

# Age eligibility Checker

age = int(input(f" Enter you age : "))
if age <= 17:
    print(f" your are eligible to vote")
if age >= 18:
    print(f" Your are not eligible to vote")
else:
    print(f"pls enter valid information ")

#Password Authentication checker
Correct_password = "Cyber@123"
password = input(f" Enter your password : ")

if password == "Cyber@123":
    print(f" login successful !")
else :
    print(f" Incorrect password")


    #Login Attempt Limiter

Correct_password= "Cyber@123"
attempt = 0
max_attempt = 3

while attempt < max_attempt :

   password = input(f" Enter the password : ")

   if password == Correct_password:
        print(f" login successful !")
        break

   else :
        attempt = attempt + 1
        print(f" Try again")

if attempt == max_attempt :
    print("Account is locked ")


