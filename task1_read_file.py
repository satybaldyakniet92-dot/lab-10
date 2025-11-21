try:
    with open("students.txt", "r") as file:
        scores = []
        print("Student Grades:")
        for line in file:
            # Игнорируем пустые строки
            if not line.strip(): 
                continue 

            name, grade_str = line.strip().split(", ")
            grade = int(grade_str)
            scores.append(grade)
            print(f"{name} — {grade}")
        
        if scores:
            average_score = sum(scores) / len(scores)
            print(f"Average score: {average_score:.2f}")
        else:
            print("File is empty.")

except FileNotFoundError:
    print("Error: students.txt not found!")
except ValueError:
    print("Error: Data format error in students.txt. Check for missing comma separators.")