def parse_input(input_str):
    if "," in input_str:
        return [item.strip() for item in input_str.split(",") if item.strip()]
    return [item.strip() for item in input_str.split() if item.strip()]

if __name__ == "__main__":
    students_input = input("Enter student names (separated by commas or spaces): ")
    subjects_input = input("Enter corresponding subjects (separated by commas or spaces): ")

    students = parse_input(students_input)
    subjects = parse_input(subjects_input)

    if len(students) != len(subjects):
        print(f"Warning: Number of students ({len(students)}) does not match number of subjects ({len(subjects)}). Only matching pairs will be mapped.")

    min_len = min(len(students), len(subjects))
    students = students[:min_len]
    subjects = subjects[:min_len]

    dict_for_loop = {}
    for i in range(len(students)):
        dict_for_loop[students[i]] = subjects[i]

    dict_comprehension = {students[i]: subjects[i] for i in range(len(students))}

    print("\nDictionary using for loop:")
    print(dict_for_loop)

    print("\nDictionary using dictionary comprehension:")
    print(dict_comprehension)

