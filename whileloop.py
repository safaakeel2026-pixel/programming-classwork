print("1")
print("2")
print("3")

count = 1 
while count <=5:
    print(count)
    count = count+1

count = 0
while count <=10:
    print(count)
    count=count+1

    print(".")
count=10
while count >=1:
    print(count)
    count = count-1 


c_name="\nplease enter the name of the city you have visited:"
c_name="\n(enter'quit'when you are finished.)"
while True:
    city=input(c_name)
    if (city == 'quit')or (city == 'QUIT') or (city =='Quit'):
        break
    else:
        print(f"I'd love to go to {city.title()}!")

print(".................")

c_name="\nplease enter the name of the city you have visited:"
c_name+="\n(enter'quit'when you are finished.)"
while True:
    city=input(c_name)
    if city.upper()=='QUIT':
        break
    else:
        print(f"I'd love to go to {city.title()}!")

count = 0
while count < 10:
    count+= 1
    if count % 2 ==0:
        continue
    print(count)
else:
    print("loop terminated")


count = 0
while count <=10:
    count+= 1
    if count %2!=0:
        continue
    print(count)
else:
    print("loop terminated")