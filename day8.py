# Program 1: Create and Write a Text File
# Objective: To create a text file and write information into it using Python.

file = open("simple.txt","w")
file.write("Welcome to cyber security  ")
file.close()
print("File created successfully")

"""" Out put"""
#File created successfully

#Program 2: Read a Text File
# Objective: To read and display the contents of an existing text file.

ffile = open("sample_w.txt", "r")

content = ffile.read()

print(content)

ffile.close()


# Program 3: Read a File Line by Line
# Objective: To read a text file one line at a time using a for loop.
file_1 = open("sample.txt", "r")

for line in file_1:
    print(line.strip())

file_1.close()