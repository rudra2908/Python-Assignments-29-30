import sys

try:

    source_file = sys.argv[1]

    with open(source_file, "r") as src:
        with open("Demo.txt", "w") as dest:
            dest.write(src.read())

    print("Demo.txt created and contents copied successfully.")

except IndexError:
    print("Please provide file name in command line.")
except FileNotFoundError:
    print("Source file does not exist.")
