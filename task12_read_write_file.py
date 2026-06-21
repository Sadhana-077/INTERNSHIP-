# Write
with open("data.txt", "w") as file:
    file.write("Welcome to Python File Handling")

# Read
with open("data.txt", "r") as file:
    content = file.read()

print(content)