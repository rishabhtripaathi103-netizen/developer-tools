# Python Automation Tool

# 📌 Overview

The **Python Automation Tool** is a command-line application developed using Python to automate common file system operations and basic Git commands. The project demonstrates how Python's built-in libraries, such as `os` and `subprocess`, can be used to interact with the operating system and execute terminal commands efficiently.

This project is designed for beginners who want to understand automation concepts while learning practical Python programming and version control fundamentals.



#🚀 Features

* 📄 Create new files automatically.
* 📁 Create new folders/directories.
* 📂 List all files and folders in the current working directory.
* 📍 Display the current working directory.
* 🔧 Initialize a Git repository using `git init`.
* 📊 Check the status of a Git repository using `git status`.
* 🔍 Display the installed Git version.
* 🗑️ Delete existing files.


---

# 🛠️ Technologies Used

* **Programming Language:** Python 3.x
* **IDE:** PyCharm
* **Libraries:**

  * `os`
  * `subprocess`
* **Version Control:** Git
* **Repository Hosting:** GitHub

---

# 📂 Project Structure

```text
developer-tools/
│── automation.py
│── README.md


# ⚙️ How It Works

When the program starts, it displays a menu with different automation options. The user selects an option by entering the corresponding number.

The application then executes the requested operation, such as creating a file or running a Git command, and displays the result before returning to the main menu.

This loop continues until the user chooses to exit the program.

# ▶️ How to Run

1. Install **Python 3.x** on your system.
2. Ensure **Git** is installed and added to your system PATH.
3. Clone or download this repository.
4. Open `automation.py` in PyCharm or any Python IDE.
5. Run the script.
6. Select an option from the displayed menu.

# 📋 Menu Options

```
1. Create File
2. Create Folder
3. List Files
4. Show Current Directory
5. Git Init
6. Git Status
7. Git Version
8. Delete File
9. Exit


# 💡 Example Use Cases
* Quickly create project files without manually opening an editor.
* Initialize a new Git repository with a single menu option.
* Check repository status directly from Python.
* Manage files and folders through an interactive interface.
* Learn how Python communicates with the operating system.


# 📚 Libraries 
The `os` module is used for operating system interactions such as:

* Creating directories
* Listing files
* Deleting files
* Getting the current working directory

### `subprocess`

The `subprocess` module executes external commands directly from Python, allowing the program to run Git commands like:

* `git init`
* `git status`
* `git --version`

---



# 🔮 Future Improvements

Potential enhancements include:

* Add file renaming functionality.
* Copy and move files.
* Read and edit file contents.
* Automatically perform `git add` and `git commit`.
* Create backups of important files.


# ✅ Advantages

* Beginner-friendly and easy to understand.
* Uses only built-in Python libraries.
* No paid software or external dependencies required.
* Demonstrates practical automation concepts.
*

The Python Automation Tool is a simple yet effective project that showcases the power of Python for automating everyday tasks. By combining file management operations with Git command execution, it provides hands-on experience in scripting, system interaction, and version control. The project serves as a strong foundation for learning more advanced automation techniques and software development practices.

