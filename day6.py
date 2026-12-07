# set
from os.path import commonpath

"""ip_address = { "172.34.22.11" ,
               "123.45.22.3",
               "123.23.12.12"
               }
print(f"Collection of unique elements stored in a single variable in sets : {ip_address}")
# Add an IP Address to a Set
ip_address.add("192.32.12.1")
print(ip_address)"""

#Program 3: Find Common IP Addresses
#Objective: To identify common IP addresses between two network log collections.

server1_ips= {"172.34.22.11" ,
               "123.45.22.3",
               "123.23.12.12"
              }


server2_ips= {"172.34.22.11" ,
               "123.45.22.3",
               "143.34.34.2"
              }

common_ips = server1_ips.intersection(server2_ips)

print(common_ips)

##Dictionaries##
#Program 4: Store IP Addresses and Their Locations
#Objective: To store IP addresses and their corresponding locations using a dictionary.

ip_location = {
    "192.34.23.2 " : " Bengaluru ",
    "132.45.23.3" : "mumbai",
    "172.34.23.5" : "Delhi"
}


