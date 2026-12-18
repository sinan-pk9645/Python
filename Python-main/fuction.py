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

def number(a,b,c,d,e):
     return max (a,b,c,d,e)

result=number(10,20,30,40,50)
print("largest value:",result)


def increment(n):
 return lambda x: x + n
add_5 = increment(5)
print(add_5(10))

count =10
def abcf():
    global count
    count=count+1
    print(count)


abcf()

count=10
def abcd():
    count=5
    def defff():
        nonlocal count
        count=count+1
        print(count)
        defff()


def abcd(*n):
    print(n)

    abcd(1,2,3,4,5,6,7,8,9,10,11,12,13)

def abcde(*n):
    sum(0)
    for i in n:
        sum+=i
        return sum
 
    abcd(abcde(1,2,3,4,5,6,7,8,9,10,11,12,13))

def details(**a):
    print(a)    
    print(a.items())
    for i,j in a.items():
        print(i,j)
details(name="john",age=36,place="pkd",state="kerala")


def details(a,*arg,**kwargs):
    print(a)
    print(arg)
    print(kwargs)


details(1,2,3,4,5,6,7,8,9,name="john",age=67,place="pkd")   

def abcd(n):
    odd_sum=0
    even_sum=0
    for i in range(1,n+1):
        if i%2==0:
            even_sum+=i

    else :
        odd_sum+=i
    print("odd sum=",odd_sum)
    print("even sum=",even_sum)    

abcd(20)


def factorial(n):
 # Base case
 if n == 0 or n == 1:
  return 1
 # Recursive case
 else:
  return n * factorial(n - 1)

 print(factorial())


def sum_list(lst):
 # Base case
 if not lst:
   return 0
 # Recursive case
 else:
   return lst[0] + sum_list(lst[1:])
# Test the function
print(sum_list([1, 2, 3, 4, 5]))

def factorial (n):
   fact=1
   for i in range(1,n+1):
      fact*=i 
      return fact
print(factorial(5))   

