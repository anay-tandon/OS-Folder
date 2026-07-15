import os

os.makedirs("datasets", exist_ok = True)

folder_name = input("Enter the subfolder name: ")

path = os.path.join("datasets", folder_name)

os.makedirs(path, exist_ok = True)

print("Folder created successfully!")