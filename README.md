
🗂️ File Handling Program in Python

This project is a command-line utility written in Python to manage files easily. It provides a simple interactive menu to create, read, update, and delete files while handling errors gracefully.
🚀 Features

File & Folder Listing → Shows all files/folders in the current directory so you know what’s available.

Create File → Make a new file and write custom data into it.

Read File → Open and read contents of an existing file safely.

Update File →

Rename an existing file.

Overwrite content completely.

Append new content without losing old data.

Delete File → Remove a file if it exists.

🛠️ Tech Stack / Modules Used

Python 3

pathlib → For easier and cleaner file path handling.

os → For file deletion and system-level operations.
📖 How It Works

Run the program in your terminal:

python fileHannddling.py


You’ll get a menu:

press 1 for creating a file
press 2 for reading a file
press 3 for updating a file
press 4 for deletion a file


Select an option and follow the instructions.

Example: If you choose 1, it asks for the file name and data to write.

If you choose 3 (update), you get three more choices → rename, overwrite, or append.

🧩 Example Usage
Creating a File
please tell your response :- 1  
please tell your file name :- notes.txt  
what you want to write in this file :- Hello, world!  
FILE CREATED SUCCESSFULLY

Reading a File
please tell your response :- 2  
which file you want to read :- notes.txt  
Hello, world!  
Readed successfully

Updating a File (append mode)
please tell your response :- 3  
tell which file you want to update :- notes.txt  
press 1 for changing the name of your file :-  
press 2 for overwriting the data of your file  
press 3 for appending some content in your file  

tell your response :- 3  
tell what you want to append :- This is new text.  

Deleting a File
please tell your response :- 4  
whuich file you want to delete :- notes.txt  
file removes successfully

💡 What I Learned from Building This

Handling files safely using Python (pathlib, os).

Implementing CRUD operations for real-world utilities.

The value of error handling with try/except to prevent program crashes.

Writing a program that’s interactive and user-friendly instead of hardcoded.

Testing edge cases (e.g., deleting non-existing files, reading folders instead of files).
