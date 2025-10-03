with open("sample.txt", "w") as file:
    file.write("Hello, this is a test file.\n")
    file.write("Python file handling is fun!\n")
    file.write("This is the last line.\n")

print(">>> Reading entire file using read():")
with open("sample.txt", "r") as file:
    print(file.read())

print("-" * 50)

print(">>> Reading line by line using readline():")
with open("sample.txt", "r") as file:
    line = file.readline()
    while line:
        print(line.strip())
        line = file.readline()

print("-" * 50)

print(">>> Reading all lines into a list using readlines():")
with open("sample.txt", "r") as file:
    for line in file.readlines():
        print(line.strip())

print("-" * 50)

print(">>> Iterating directly over the file object:")
with open("sample.txt", "r") as file:
    for line in file:
        print(line.strip())
