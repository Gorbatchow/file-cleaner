import string
import os 
import shutil 

# Source path 
source = 'C:/Users/Karol/Desktop'

# Destination path 
destination = 'C:/Users/Karol/Desktop/Dokumenty'

# List files and directories 
print("Before moving files:") 
print(os.listdir(source),"\n") 

#List of files in source path
list_of_files=os.listdir(source)

#Shorts to match
list_of_folders=os.listdir(destination)

def short(file):
    x = [ word[0] for word in file.split() ]
    return ''.join(x)

shorts =[]
folders = []
for file in list_of_folders:
    if file != 'desktop.ini' and file != 'Różne' and '.' not in file:
        shorts.append(short(file))
        folders.append(file)

# Move the content of source to destination
for file in list_of_files:

    count = 0
    for i in range(len(shorts)):
        y = file.find(shorts[i])
        if y != -1 and file != 'ASB':
            print(f"pozycja skrotu {shorts[i]}: {y}, dla pliku: {file}, wyeksportowany skrot: {file[y:y+len(shorts[i])]}")
            break

    if file[y:y+len(shorts[i])] in shorts:
        dest = shutil.move(os.path.join(source,file), os.path.join(destination, folders[i]))
        count = 1
        # Print path of newly created file 
        print("Destination path:", dest, "\n")  
    

# List files and directories 
print("After moving files:")
if  list_of_files == os.listdir(source):
    print("No files were moved")
else:
    print(os.listdir(source))



