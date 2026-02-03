
filename = input("Enter file name: ")

try:

    with open(filename, 'r') as file:

        content = file.read()

        words = content.split()


        word_count = len(words)

    print(f"Total number of words in {filename} is: {word_count}")

except FileNotFoundError:
    print("File not found. Please check the file name.")
