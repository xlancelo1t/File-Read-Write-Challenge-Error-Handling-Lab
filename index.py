# File Read & Write Challenge + Error Handling Lab

# Ask the user for the filename
filename = input("Enter the filename to read: ")

try:
    # Try opening the file in read mode
    with open(filename, "r") as f:
        content = f.read()
    
    # Modify the content (example: make it uppercase)
    modified_content = content.upper()

    # Write the modified content to a new file
    new_filename = "modified_" + filename
    with open(new_filename, "w") as f:
        f.write(modified_content)

    print(f"Modified file has been saved as {new_filename}")

except FileNotFoundError:
    # Error if file does not exist
    print("Error: The file does not exist. Please check the filename.")

except PermissionError:
    # Error if file cannot be opened due to permission issues
    print("Error: You don’t have permission to read this file.")
