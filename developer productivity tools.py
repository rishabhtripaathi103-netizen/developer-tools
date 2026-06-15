import os
import subprocess


def create_file():
    filename = input("Enter the file name (with extension): ")

    try:
        with open(filename, "w") as file:
            file.write("This file was created using Python Automation Tool.\n")

        print(f"File '{filename}' created successfully!")

    except Exception as e:
        print("Error:", e)


def create_folder():
    folder = input("Enter folder name: ")

    try:
        os.makedirs(folder, exist_ok=True)
        print(f"Folder '{folder}' created successfully!")

    except Exception as e:
        print("Error:", e)


def list_files():
    print("\nFiles in current directory:\n")

    for item in os.listdir():
        print(item)


def show_current_directory():
    print("\nCurrent Directory:")
    print(os.getcwd())


def git_init():
    try:
        subprocess.run(["git", "init"], check=True)
        print("Git repository initialized successfully!")

    except Exception as e:
        print("Error:", e)


def git_status():
    try:
        subprocess.run(["git", "status"], check=True)

    except Exception:
        print("Current folder is not a Git repository.")


def git_version():
    try:
        subprocess.run(["git", "--version"], check=True)

    except Exception:
        print("Git is not installed.")


def delete_file():
    filename = input("Enter file name to delete: ")

    try:
        os.remove(filename)
        print("File deleted successfully!")

    except FileNotFoundError:
        print("File not found.")

    except Exception as e:
        print("Error:", e)


while True:

    print("\n==============================")
    print(" PYTHON AUTOMATION TOOL")
    print("==============================")
    print("1. Create File")
    print("2. Create Folder")
    print("3. List Files")
    print("4. Show Current Directory")
    print("5. Git Init")
    print("6. Git Status")
    print("7. Git Version")
    print("8. Delete File")
    print("9. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        create_file()

    elif choice == "2":
        create_folder()

    elif choice == "3":
        list_files()

    elif choice == "4":
        show_current_directory()

    elif choice == "5":
        git_init()

    elif choice == "6":
        git_status()

    elif choice == "7":
        git_version()

    elif choice == "8":
        delete_file()

    elif choice == "9":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")