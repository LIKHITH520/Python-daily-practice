# Replace Words using string method

message = " I am learning java ".strip()
print(f" original statement :  {message}")
print( " aftr replace : " ,message.replace("java", "python "))

# Program 4: Search for a Word in a String
alert = " login failed "
if "failed" in alert :
    print(" Security alert : failed login detected")
else :
    print("No suspicious activity is detected")

# Program 6: Clean and Search Sample Security Logs
# This is particularly important for your PCAP Analytics and SOC project.
logs = [
    "  FAILED LOGIN from 192.168.1.10  ",
    "SUCCESSFUL LOGIN from 192.168.1.20",
    "  FAILED LOGIN from 192.168.1.15 ",
    "Connection Established"
]

for log in logs :

    clean_log = log.strip().lower()
    if "failed" in clean_log :
        print(" Security alert failed loging is detected ", clean_log)
    else:
        print("Normal", clean_log)