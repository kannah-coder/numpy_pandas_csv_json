import json

# Step 1: Read from the file
with open("class.json", "r") as f:
    content = json.load(f)  # ✅ Read existing JSON

 
# Step 2: Write new data into the file
with open("class.json", "w") as f:
    """
     json_string=json.dumps("student")
    f.write(json_string)  # ✅ Overwrite with new data

    """
    json.dump("student", f, indent=4)  # ✅ Overwrite with new data
 


    
"""
OS METHOS:
FILE AND FOLDERS :

os methoods
os.stat(file_path).st_size 
os.mkdir("folder")	Create a new folder
os.makedirs("a/b/c")	Create nested folders
os.rmdir("folder")	Remove empty folder
os.remove("file.txt")	Delete a file
os.rename("a.txt", "b.txt")	Rename a file or folder
os.listdir("path")	List files/folders in a directory
os.getcwd()	Get current working directory
os.chdir("path")	Change current working directory

FILE INFORMATION:

os.path.exists("file.txt")	Check if file or folder exists
os.path.isfile("file.txt")	Check if it's a file
os.path.isdir("folder")	Check if it's a directory
os.path.getsize("file.txt")	Get file size (in bytes)
os.stat("file.txt")	Get file metadata (size, created time, etc.)

🧠 PATH UTILITIES (os.path)
Method	Description
os.path.join("folder", "file.txt")	Join folder & filename safely
os.path.basename(path)	Get file name from path
os.path.dirname(path)	Get folder name from path
os.path.split(path)	Split into folder and file
os.path.splitext("a.txt")	Split file into name and extension

🖥 SYSTEM RELATED
Method	Description
os.system("command")	Run a system command (like in terminal)
os.environ	Access environment variables
os.name	Get OS name ('nt' for Windows, 'posix' for Unix/Linux/Mac)


"""