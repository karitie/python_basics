import os
# # r=read
# # a=append
# # w=write
# # x=create

f=open("names.txt","r")
# print(f.read())
#print(f.read(4))
# print(f.readline())
# print(f.readline())

# Read-returns error if file does not exist
for line in f:
    print(line)

f.close()

try:
    f=open("names.txt")
    print(f.read())
except:
    print("File doesn't exist")
finally:
   f.close()

# Append-creates the file if it does not exist
# Adds to the list

f=open("names.txt","a")
f.write("Sam\n")
f.close()

f=open("names.txt")
print(f.read())
f.close()

# Write-overwrites the file if it exists
f=open("context.txt","w")
f.write("Hello, world!")
f.close()

f=open("context.txt")
print(f.read())
f.close()

# Ways of creating a new file
# 1.Opens a file for writing, creates the file if it does not exist
f=open("name_list.txt","w")
f.close()

# 2.Creates the specified file, but returns an error if the file exists
if not os.path.exists("sam.txt"):
    f=open("sam.txt","x")
    f.close()

# Delete a file
# Avoid an error if it doesn't exist
if os.path.exists("sam.txt"):
    os.remove("sam.txt")
else:
    print("The file does not exist")

if os.path.exists("name_list.txt"):
    os.remove("name_list.txt")
else:
    print("The file does not exist")

with open("more_names.txt") as f:
    content=f.read()

with open("names.txt","w") as f:
    f.write(content)