filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as file:
        content = file.read()

    print("\n--- File Content ---")
    print(content)

except FileNotFoundError:
    print("Error: The file does not exist. Please check the filename and try again.")
except IOError:
    print("Error: The file could not be read.")

# Program to read a file and write a modified version to a new file

def modify_content(content):
    """Modify the file content (example: convert to uppercase)."""
    return content.upper()

filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as file:
        content = file.read()
    modified_content = modify_content(content)

    new_filename = "modified_" + filename

    with open(new_filename, "w") as new_file:
        new_file.write(modified_content)

    print(f"\nFile processed successfully!")
    print(f"Modified file saved as: {new_filename}")

except FileNotFoundError:
    print("Error: The file does not exist. Please check the file path.")
except IOError:
    print("Error: The file could not be read or written.")
