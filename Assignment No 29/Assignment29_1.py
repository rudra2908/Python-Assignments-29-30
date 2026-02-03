import os

fname = input("Enter file name: ")
    
if os.path.isfile(fname):
    print(fname, "exists in the current directory.")
else:
    print(fname, "does not exist in the current directory.")

