
file_name = input("Enter file name: ")
search_string = input("Enter string to search: ")

try:

    with open(file_name, "r") as file:
        data = file.read()
        
        count = data.count(search_string)
        
        print("Frequency of", search_string, "is:", count)

except FileNotFoundError:
    print("File does not exist.")
