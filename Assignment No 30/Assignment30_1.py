
filename = input("Enter file name: ")

try:
    
    with open(filename, 'r') as file:
        
        line_count = len(file.readlines())

    print(f"Total number of lines in {filename} is: {line_count}")

except FileNotFoundError:
    print("File not found. Please check the file name.")
