name = input("Enter your name here")
rev = ""
for i in name:
    rev = i + rev
print("The reverse of your name is",rev)
print("Your original name is ",name)