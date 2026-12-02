snacks = ["mars","lays","oreo"]
print(snacks[0]) # first element 
print(snacks[2])
print(snacks[1])
print(snacks[-1]) # last element (negative index starts fron -1 not 0)
print(snacks[-2])
print(snacks[1])

                             # modifying the elements of the list 

#to re-assign a value 
snacks [0] = "galaxy"

# to add a value in the list 
snacks.append("galaxy") # adds a element to the last
print(snacks)

# inserting an element at a particular place
snacks.insert(3,"galaxy") # at index 3, the end 
snacks.insert(0,"doritos") # at the begining
snacks.insert(1,"coke") # at index 
#print(snacks) 

# removing an element at a particular place 
#print = snacks.pop(0) 


# can remove the value based on the names
print = snacks.remove("coke") # output = NONE THE VALUE IS REMOVED SO THE OUTPUT WILL BE None


# tofind the length of the list
 
print(len(snacks))