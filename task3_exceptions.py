try:
    with open("students_non_existent.txt", "r") as file:
        data = file.readlines()
except FileNotFoundError:
    print("Error: File not found!")
else:
    print("File read successfully.")
finally:
    print("Program completed.")