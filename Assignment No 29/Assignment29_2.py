
file_name = input("Enter file name: ")

try:
    file = open(file_name, "r")
    
    
    data = file.read()
    print("\nContents of", file_name, "are:\n")
    print(data)
    
    file.close()

except FileNotFoundError:
    print("File does not exist.")
