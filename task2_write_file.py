name = input("Enter student name: ")
grade = input("Enter student grade: ")

with open("students.txt", "a") as file:
    file.write(f"\n{name}, {grade}")
    print("Record added successfully!")