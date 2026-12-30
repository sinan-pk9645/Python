import re
text = "Hello world"
print(re.search(r"world", text))


text = "Hello world"
print(re.match(r"Hello", text))

text = "I have 2 apples and 5 oranges."
print(re.findall(r"\d+", text)) 


text = "The price is 45 dollars, 30 cents, and 50 rupees."
print(re.findall(r"\d+", text))

text = "I have 2 apples and 5 oranges."
for match in re.finditer(r"\d+", text):
 print(match.group(), "at", match.start())

text = "Hello 123, welcome 456!"
print(re.sub(r"\d+", "number", text))

text = "apple, orange; banana, grape"
print(re.split(r"[;,]", text)) 


text = "John: 34, Alice: 45, Bob: 23"
print(re.findall(r"(\w+): (\d+)", text))

pattern = re.compile(r"\d+")
text = "123 apples and 456 oranges"
print(pattern.findall(text)) 


text = "HELLO world"
print(re.search(r"hello", text, re.IGNORECASE))

text = """first line
second line
third line"""
# Find all lines starting with 's'
print(re.findall(r"^s\w+", text, re.MULTILINE)) 


text = "Hello\nWorld"
# Normal dot (.) → won't cross newline
print(re.search(r"Hello.*World", text)) 

email = "user@example.com"
if re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
 print("Valid email")
else:
 print("Invalid email")

 text = "Price: $123.45"
print(re.sub(r"[^0-9.]", "", text))


text = "Card: 1234-5678-9012-3456"
print(re.sub(r"\d{4}-\d{4}-\d{4}", "****-****-****-****", text))


