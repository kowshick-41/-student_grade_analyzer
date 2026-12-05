
# Student Grade Analyzer
# Week 1 Python Project

def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def analyze_student():
    students = {}

    name = input("Enter student name: ")

    subjects = ["English", "Maths", "Science", "Computer", "Social"]

    marks = []

    for subject in subjects:
        mark = float(input(f"Enter marks in {subject} (out of 100): "))

        while mark < 0 or mark > 100:
            print("Please enter marks between 0 and 100.")
            mark = float(input(f"Enter marks in {subject}: "))

        marks.append(mark)

    total = sum(marks)
    average = total / len(marks)

    grade = calculate_grade(average)

    if all(mark >= 35 for mark in marks):
        status = "PASS"
    else:
        status = "FAIL"

    students[name] = {
        "marks": marks,
        "total": total,
        "average": average,
        "grade": grade,
        "status": status
    }

    print("\n====== STUDENT REPORT ======")
    print("Student Name:", name)
    print("Total Marks:", total, "/ 500")
    print("Average:", round(average, 2), "%")
    print("Grade:", grade)
    print("Result:", status)
    print("============================")


analyze_student()
