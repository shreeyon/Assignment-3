#2. Write a python code to show the use of fseek in files.
with open('shriyon.txt',"w") as file:
    file.write("Welcome to Python programming")

with open("shriyon.txt","r") as file:
    print(file.read())

    file.seek(0)
    print("Reading file from the first line i.e reference position=0")
    print(file.read())
    file.seek(6)
    print("Reading file from the 6th position")
    print(file.read())

