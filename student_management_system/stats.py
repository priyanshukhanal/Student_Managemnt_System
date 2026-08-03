from student_management_system import students

def show_statistics():

    if len(students) == 0:

        print("No Student Data.")

        return

    highest = students[0]

    lowest = students[0]

    total = 0

    for student in students:

        total += student["average"]

        if student["average"] > highest["average"]:

            highest = student

        if student["average"] < lowest["average"]:

            lowest = student

    class_average = total / len(students)

    print("\nClass Statistics")

    print("Total Students :", len(students))

    print("Highest Average :", highest["name"], highest["average"])

    print("Lowest Average :", lowest["name"], lowest["average"])

    print("Class Average :", round(class_average,2))