
source_file = input("Enter existing file name (source): ")
destination_file = input("Enter new file name (destination): ")

try:

    with open(source_file, 'r') as src:
        content = src.read()

    with open(destination_file, 'w') as dest:
        dest.write(content)

    print(f"Contents of {source_file} copied into {destination_file}")

except FileNotFoundError:
    print("Source file not found. Please check the file name.")
