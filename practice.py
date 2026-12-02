name="safa akeel"
print(name.title())#print the first letter of name in upper case.
print(name.upper())#prints the name in upper case.
print(name.lower())# prints the name in lower case.

first_name="habibah"
last_name="akeel"
full_name=f"{first_name} {last_name}"# F=format , prints the name instead of using concatination.
print(full_name)
print(f"welcome,{full_name.upper()}")# prints the full name in upper case.

# concatenation of 3 words 
name="habibah   "#leave some space,as + does not add space?
name1="akeel "
name2="bandarkar "
print(name + name1 + name2)

# add a space(tab),using the character conbinaton /t 
print("my name is /t safa".title())#use the right slash.
print("my name is \t safa".title())

#to add a new line use the character conbination= \n
print("\n")
print("my\nname\nis\nsafa\n".title())
print("\n")

print("name=\n\tsafa\n\takeel\n\tyakub".upper())

#python program showing a use of input 
val = input("enter your name:")
print("hello",val)