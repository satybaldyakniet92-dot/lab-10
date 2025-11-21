class LowScoreError(Exception):
    pass

try:
    grade_input = input("Enter grade: ")
    grade = int(grade_input)

    if grade < 50:
        raise LowScoreError("Score too low! Student failed.")
    
    print("Grade accepted.")

except LowScoreError as e:
    print("Custom Exception:", e)
except ValueError:
    print("Error: Invalid input. Grade must be a number.")