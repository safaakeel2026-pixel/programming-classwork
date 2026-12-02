snacks=["mars","lays","oreo"]
snacks.sort() # MAKES LIST IN ALPHABETICAL ORDER PERMANENTLY
print(snacks)
snacks.sort(reverse=True) # MAKES LIST IS IN REVERSE ALPHABETICAL ORDER IF TRUE PERMANENTLY
print(snacks)

print("original list:",snacks)
print("sorted A-Z:", sorted(snacks)) # MAKES LIST IN ALPHABETICAL ORDER tempo
print("sorted Z-A:", sorted(snacks, reverse= True))
print("original again:",snacks)

snacks.reverse()
print (snacks)
print(len(snacks))


for snack in snacks: 
    print("the",snacks.index(snack),"element is",snack)
#the 0 element is lays
#the 1 element is mars
#the 2 element is oreo

for snack in snacks: 
    print("the",snacks.index(snack)+1,"element is",snack)

# the 1 element is lays
#the 2 element is mars
#the 3 element is oreo