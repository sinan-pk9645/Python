
# try:
#  num = int(input("Enter a number: "))
#  result = 10 / num
# except ZeroDivisionError:
#  print("Division by zero is not allowed!")
# else:
#  print(f"The result is {result}")
# finally:
#  print("This will always be printed.")


# try:
#  check_number(-10)
# except NegativeNumberError as e:
#  print(e)



# file = open("example.txt", "r")
# content = file.read()
#   print(content)
# file.close()


# file = open("example.txt", "a")
# file.write("\nAppending more content.")
# file.close()


# try:
#  file = open("nonexistent_file.txt", "r")
# except FileNotFoundError:
#  print("The file does not exist.")



with open("example.txt", "r") as file:
 content = file.read()
 print(content)

 
