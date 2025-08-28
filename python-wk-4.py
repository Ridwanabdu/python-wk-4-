def modify_content(content):
    return content.upper()

# input file name
input_filename = input("Enter the name of the file to read: ")

try:
    # opening and reading the input file
    with open(input_filename, 'r') as infile:
        content = infile.read()
    
    # Modify the content
    modified_content = modify_content(content)
    
    # Write to a new file (e.g., add '_modified' to filename)
    output_filename = input_filename.split('.')[0] + "_modified.txt"
    with open(output_filename, 'w') as outfile:
        outfile.write(modified_content)
    
    print(f"File successfully read and modified content written to '{output_filename}'")

except FileNotFoundError:
    print("Error: The file you specified does not exist.")
except PermissionError:
    print("Error: You don't have permission to read this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
