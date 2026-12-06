# for loop
# Example 1: Print numbers from 1 to 10
"""for i in range(1,11):
     print(i)"""

'''i = 0
while i <= 6:
    print(i)
    i = i + 1'''

# Program 1: Print Numbers
# Program Name: Number Printing Using For Loop
#
# Objective: Print numbers from 1 to 100 using a for loop.

'''for i in range(1,101):
    print(i)'''

# Program 2: Scan a List
# Program Name: Scan a List of IP Addresses
#
# Objective: Use a loop to scan and display a list of IP addresses.

'''ip_address = [
    "192.168.1.1",
    "192.168.1.2",
    "192.168.1.3",
    "10.0.0.1",
    "10.0.0.2"
]

for i in ip_address :
    print(f"scanning og ip address   {i}")'''

# Program 3: Count Failed Login Attempts
# Program Name: Failed Login Detection System
#
# Objective: Count how many unsuccessful login attempts occurred.

'''login_attempt = [
    "success",
    "failed",
    "failed",
    "success",
    "failed",
    "success",
    "failed"
]
count = 0
for attempt in login_attempt:

    if attempt == "failed" :
        count = count +1

print(f" Total login attempt : {len(login_attempt)}")
print(f" The number of failure attempts are : {count}") '''


# Program 4: Failed Login Attempt Monitoring and Security Alert System
# Program Name: Failed Login Attempt Monitoring System
#
# Objective: To accept five login attempts from the user, count unsuccessful login attempts, and generate a security alert
# if three or more failed login attempts are detected.

  # main see this
'''failed_attempts = 0

for attempt in range(5):
    status = input(f" Enter the status :  ").strip() # remove the space beginning and end

    if  status == "failed":
        failed_attempts = failed_attempts + 1

if failed_attempts >= 3 :
    print(f"  warning Suspicious login attempts detected")
else :
    print(" Login activity is normal ")'''

# 	Print even numbers from 1 to 50
'''for i in range(1,51):
    if i % 2 == 0 :
        print(i)'''
# 	Find the sum of numbers from 1 to 100
'''total  = 0
for sum_num in range(1,101):
   total = total + sum_num
print(total)'''

# B. Final Coding Challenge
#
# Build a program that accepts 10 login statuses and:
# - Counts successful logins.
# - Counts failed logins.
# - Displays both counts.
# - Generates a security alert if failed attempts are 5 or more.

success_login = 0
failed_login = 0
total_count = 0


for i in  range(10) :
    status = input(f" Enter login status : ").strip()
    total_count = total_count + 1

    if status == "success":
      success_login = success_login + 1

    elif status == "failed":
          failed_login = failed_login + 1
    else:
        print("invalid status")

print(f" Total success full login :  {success_login}")
print(f" Total failed login : {failed_login}")
print(f" Total number login attempts : {total_count}")

if failed_login >= 5:
    print(f" warning suspicious alerts are detected")
else :
    print(f" login actives are normal  ")
































