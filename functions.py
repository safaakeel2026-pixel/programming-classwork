
def greet_user(name):
    print(f" Good Morning {name}") # wont print unless u call it

greet_user('bishneen') # used this to call the def function 
print("..........")




# can use as many argumentswe want 
def greet_user(name,course,ID):
    print(f" Good Morning {name},your course is  {course} and ID {ID}") # wont print unless u call it

greet_user('bishneen',"creative computing","1234")

# slide 11
def greet_user(name,course,ID):
    print(f" Good Morning {name},your course is  {course} and ID {ID}") # wont print unless u call it

greet_user('bishneen',"creative computing","1234")



#Write a function called favorite_film() that accepts one parameter, title.
#The function should print a message such as: One of your favorite films is: Avengers

def favorite_flim(flim_name):
    print(f"one of your favorite flim is {flim_name}")

flim= input("enter your favorite flim: ")
favorite_flim('Avengers')

# functions with return values (4 types of funvtions??)

def sum(a,b):
    a = 5
    b = 4
    return a+b
result=sum(5,4)

print(result)# prints 9
print(sum(5,7))# prints 12 

n = int(input("enter a number:"))
sum = 0
while(n>=1):
    sum = sum + n 
    n = n-1


print(sum)