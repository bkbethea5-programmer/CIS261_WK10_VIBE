#Akeeya Bethea
#CIS261
#Wk10 VIBE Coding




import os

FILE_NAME = "student_grades.txt"


def load_students():
    students = []
    if not os.path.exists(FILE_NAME):
        return students

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                parts = line.split("|")
                if len(parts) != 7:
                    continue

                name, student_id, test1, test2, test3, average, grade = parts
                try:
                    students.append({
                        "name": name,
                        "id": student_id,
                        "test1": float(test1),
                        "test2": float(test2),
                        "test3": float(test3),
                        "average": float(average),
                        "grade": grade,
                    })
                except ValueError:
                    continue
    except OSError as error:
        print(f"Error loading students: {error}")

    return students


def save_students(students):
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            for student in students:
                line = (
                    f"{student['name']}|{student['id']}|{student['test1']:.2f}|"
                    f"{student['test2']:.2f}|{student['test3']:.2f}|"
                    f"{student['average']:.2f}|{student['grade']}\n"
                )
                file.write(line)
        print(f"Student records saved to {FILE_NAME}.")
    except OSError as error:
        print(f"Error saving students: {error}")


def calculate_average(test1, test2, test3):
    return (test1 + test2 + test3) / 3.0


def calculate_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def prompt_float(prompt_text):
    while True:
        value = input(prompt_text).strip()
        if value.upper() == "ESC":
            return None
        try:
            number = float(value)
            if number < 0 or number > 100:
                print("Please enter a score between 0 and 100.")
                continue
            return number
        except ValueError:
            print("Invalid number. Enter a numeric score or ESC to cancel.")


def add_student(students):
    print("\nAdd New Student Record")
    name = input("Student name (or ESC to cancel): ").strip()
    if name.upper() == "ESC":
        return

    student_id = input("Student ID (or ESC to cancel): ").strip()
    if student_id.upper() == "ESC":
        return

    test_scores = []
    for index in range(1, 4):
        score = prompt_float(f"Test {index} score (0-100) or ESC to cancel: ")
        if score is None:
            print("Student entry canceled.")
            return
        test_scores.append(score)

    average = calculate_average(*test_scores)
    grade = calculate_grade(average)

    students.append({
        "name": name,
        "id": student_id,
        "test1": test_scores[0],
        "test2": test_scores[1],
        "test3": test_scores[2],
        "average": average,
        "grade": grade,
    })

    print(f"Added {name} with average {average:.2f} and grade {grade}.")


def display_students(students):
    if not students:
        print("No student records to display.")
        return

    print("\nStudent Records")
    print("{:<20} {:<12} {:>7} {:>7} {:>7} {:>9} {:>6}".format(
        "Name", "ID", "Test1", "Test2", "Test3", "Average", "Grade"
    ))
    print("-" * 72)
    for student in students:
        print("{:<20} {:<12} {:>7.2f} {:>7.2f} {:>7.2f} {:>9.2f} {:>6}".format(
            student["name"],
            student["id"],
            student["test1"],
            student["test2"],
            student["test3"],
            student["average"],
            student["grade"],
        ))


def class_statistics(students):
    if not students:
        print("No student records for statistics.")
        return

    averages = [student["average"] for student in students]
    highest = max(averages)
    lowest = min(averages)
    class_avg = sum(averages) / len(averages)

    print("\nClass Statistics")
    print(f"Highest average: {highest:.2f}")
    print(f"Lowest average: {lowest:.2f}")
    print(f"Class average : {class_avg:.2f}")


def search_student(students):
    if not students:
        print("No student records to search.")
        return

    query = input("Enter student name to search (or ESC to cancel): ").strip()
    if query.upper() == "ESC":
        return

    results = [student for student in students if query.lower() in student["name"].lower()]

    if not results:
        print(f"No student found matching '{query}'.")
        return

    print(f"\nSearch results for '{query}':")
    print("{:<20} {:<12} {:>7} {:>7} {:>7} {:>9} {:>6}".format(
        "Name", "ID", "Test1", "Test2", "Test3", "Average", "Grade"
    ))
    print("-" * 72)
    for student in results:
        print("{:<20} {:<12} {:>7.2f} {:>7.2f} {:>7.2f} {:>9.2f} {:>6}".format(
            student["name"],
            student["id"],
            student["test1"],
            student["test2"],
            student["test3"],
            student["average"],
            student["grade"],
        ))


def main_menu():
    students = load_students()
    print("Student Grade Calculator")
    print("Loaded {} student(s) from {}.".format(len(students), FILE_NAME if os.path.exists(FILE_NAME) else FILE_NAME))

    while True:
        print("\nMenu")
        print("1. Add new student")
        print("2. Display all students")
        print("3. Show class statistics")
        print("4. Search student by name")
        print("5. Save records")
        print("ESC. Exit")

        choice = input("Choose an option: ").strip()
        if choice.upper() == "ESC":
            save_students(students)
            print("Exiting program. Goodbye!")
            break

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            class_statistics(students)
        elif choice == "4":
            search_student(students)
        elif choice == "5":
            save_students(students)
        else:
            print("Invalid selection. Please choose a valid menu option.")


if __name__ == "__main__":
    main_menu()

