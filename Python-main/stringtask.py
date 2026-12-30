a="hello"
print(a.upper())

a="PYTHON"
print(a.lower())

a="hello world"
print(a.replace("world","python"))

a="hello"
print(a[1:4])

a="python"
print(a[::-1])

a="hello"
b="world"
print(a+""+b)

a="hi"
print(a*3)

a="concatenate"
print("cat" in a)

a="banana"
print(a.count())

a="hello"
print(a.strip())

a="hello"
print(a.find("o"))

a="a,b,c,d"
print(a.split())

a=["a","b","c","d"]
print("".join(a))

a="abcdef"
print(a[::2])

a="banana"
print(a.replace("a","e"))

a="hello123"
print(a.isalnum())

a="python"
print(a.capitalize())

a="hello world"
print(a.title())

a="python"
print(a.replace("a","").replace("e","").replace("o","").replace("u",""))


a="madam"
print(a==a[::-1])
