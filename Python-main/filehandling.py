a=open("sample.txt","r")
print(a.read())
a.close()

file = open("sample.txt", "r")
lines = file.readlines()
print(lines)
file.close()

file = open("sample.txt", "r")
line1 = file.readline()
print(line1)
file.close()

file = open("sample1.txt", "w")
file.write("Hello, World!")
file.close()

file = open("sample.txt", "w")
lines = ["Hello\n", "Welcome to Python file handling\n"]
file.writelines(lines)
file.close()


file = open("sample.txt", "a")
file.write("Appended text.\n")
file.close()

file = open("sample.txt", "r")
file.seek(5) # Move to 5th byte from the start
print(file.read())
file.close()
