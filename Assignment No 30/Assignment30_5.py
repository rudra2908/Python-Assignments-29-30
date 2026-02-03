
filename = input("Enter file name: ")
search_word = input("Enter word to search: ")

try:

    with open(filename, 'r') as file:
        content = file.read()

        if search_word in content:
            print(f"The word '{search_word}' is found in {filename}")
        else:
            print(f"The word '{search_word}' is NOT found in {filename}")

except FileNotFoundError:
    print("File not found. Please check the file name.")
