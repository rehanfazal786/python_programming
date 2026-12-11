import os 

directory_path = '/New folder'

# List all files and directories in the specific path
contents = os.listdir(directory_path)

# Print each file and directory name
for item in contents:
    print(item)

    import os

path = '/'
entries = os.listdir(path)
for entry in entries:
    print(entry)

import os 

# Select the directory whose content you want to list
directory_path = '/'

# Use the os module to list the directory content
contents = os.listdir(directory_path)

# Print the contents of the directory
print(contents)