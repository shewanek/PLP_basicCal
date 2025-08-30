filename = input("Enter filename: ")
try:
    with open(filename, "r") as f:
        print(f.read())
except FileNotFoundError:
    print("Error: The file does not exist.")
except IOError:
    print("Error: Cannot read the file.")
