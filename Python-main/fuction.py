#function definition
def greet():
    print("hello world")

#function call
greet()

def greet(name,age):#parameters
    print(f"welcome{name} your age is{age}")
greet("john",25)#arguments
greet("jake",26)
#positional argument
def greet (name,age,place):
    print(f"welcome{name}your age is {age}and you are from {place}")

greet("john",25,"palakkad")

#key argument
greet(age=26,place="ekm",name="jake")

#defult argument
def greet(name,age,place="no place"):
    print(f"welcome{name}your age is{age}and you are from {place}")

greet("john",25)
greet("john",25,"palakkad")
greet(age=28,name="jake")



def add(a,b):
    '''this adds two numbers'''
    print(a+b)
add(10,20)
print(add.__doc__)


#print vs return
def multiply(a,b):
    print(a*b)

result =multiply(4,5)
print(result)

def multiply (a,b):
    return a*b

result =multiply(4,5)
print(result)


number =[1,2,3,4,5,6,7,8,9,10]
squared = map (lambda x: x**2,number)
print(list(squared))

number =[1,2,3,4,5,6,7,8,9,10]
filter_data=filter(lambda x: x%2==0,number)
print(list(filter_data))

from functools import reduce

number =[1,2,3,4,5,6,7,8,9,10]
sum_result =reduce(lambda x,y:x+y,number,0)
print(result)
