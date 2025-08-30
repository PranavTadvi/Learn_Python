import os
import shutil

if os.path.exists("hello.txt"):
    os.remove("hello.txt")
    print("File deleted.")
else:
    print("File does not exist.")

if os.path.exists("Folder1"):
    os.rmdir("Folder1")
    print("Folder deleted.")

else:
    print("Folder does not exist.")

if os.path.exists("Folder2"):
    shutil.rmtree("Folder2")
    print("Folder tree deleted.")
else:
    print("Folder tree does not exist.")
