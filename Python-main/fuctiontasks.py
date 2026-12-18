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

def largest(a,b,c):
    if a>b and a>b:
        return a
    elif b > a and b > c:
        return b
    else:
        return c
    
a=int(input(10))
b=int(input(20))
c=int(input(30))

print("largest:",largest(a,b,c))


def lissum(numbers):
    total =0
    for i in numbers:
        total+ i
        return total
numbers =[10,20,30,40,50]
print("sum:",lissum(numbers))    


def even_numbers(numbers):
    result =[]
    for i in numbers:
        if i % 2==0:
            result.append(i)
    return result
numbers =[10,25,30,45,50]
print(even_numbers(numbers))  

def string_length(sinan):
    return len(sinan)

name=input("my name is ")
print("length:",string_length(name))