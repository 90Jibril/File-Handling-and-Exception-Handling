def read_and_write_file():
    try:
        
        input_file = input("Enter the filename to read: ")

        
        with open(input_file, "r") as f:
            content = f.read()


        modified_content = content.upper()

     
        output_file = input("Enter the filename to save the modified version: ")

        
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"✅ Modified content has been written to '{output_file}'")

    except FileNotFoundError:
        print("❌ Error: The file does not exist. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read/write this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")
    finally:
        print("🔚 File processing complete.")

read_and_write_file()
