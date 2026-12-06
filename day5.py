# Program 1: Store IP Addresses in a List
#
# Objective: To create a list and store multiple IP addresses.

"""ip_address = ["19.19.20.121", "23,21,31,191", "12,23,12,123"]
print(ip_address)"""

# Program 2: Add a New IP Address
# Objective: To add a new IP address using the append() method.

ip_address1 = ["19.10.89.100", "23.21.31.191"]
ip_address1.append("101.23.12.12")
print(ip_address1)
ip_address1.insert(1,"12.23.43.123")
print(ip_address1)
ip_address1.remove("19.10.89.100")
print(ip_address1)
# Program 5: Count Duplicate IP Addresses
# Objective: To count how many times a particular IP address appears.
count = ip_address1.count("23,21,31,191")
print(count)
print(ip_address1)