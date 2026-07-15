def calculate_grade(percentage):
    if percentage >= 90:
        return "Grade A"
    elif percentage >= 80:
        return "Grade B"
    elif percentage >= 70:
        return "Grade C"
    elif percentage >= 60:
        return "Grade D"
    elif percentage >= 40:
        return "Grade E"
    else:
        return "Grade F"

def main():
    subjects = ["Physics", "Chemistry", "Biology", "Mathematics", "Computer"]
    marks = []
    
    print("Enter the marks for the following subjects (out of 100):")
    for subject in subjects:
        while True:
            try:
                mark = float(input(f"{subject}: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks should be between 0 and 100. Please enter again.")
            except ValueError:
                print("Invalid input. Please enter a valid number.")
    
    total_marks = sum(marks)
    percentage = (total_marks / (len(subjects) * 100)) * 100
    grade = calculate_grade(percentage)
    
    print("\n--- Result Summary ---")
    print(f"Total Marks Obtained: {total_marks:.2f} / 500")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")

if __name__ == "__main__":
    main()
