from student_management_system import (
    students,
    is_data_modified,
    input_integer,
    input_string,
    input_gender,
    calculate_average,
    roll_exists,
    get_student
)

#Add student
def add_student():

    global is_data_modified

    print("\nAdd Student")

    roll = input_integer("Roll Number : ")

    if roll_exists(roll):

        print("Roll number already exists.")
        return

    name = input_string("Name : ")

    age = input_integer("Age : ")

    gender = input_gender()

    marks = []

    for i in range(3):

        mark = input_integer(f"Subject {i+1} Marks : ")

        marks.append(mark)

    average = calculate_average(marks)

    student = {
        "roll": roll,
        "name": name,
        "age": age,
        "gender": gender,
        "marks": marks,
        "average": average
    }

    students.append(student)

    is_data_modified = True

    print("Student Added Successfully.")

#View student
def view_students():

    if len(students) == 0:

        print("No Student Found.")
        return

    for student in students:

        print("---------------------")

        print("Roll :", student["roll"])

        print("Name :", student["name"])

        print("Age :", student["age"])

        print("Gender :", student["gender"])

        print("Marks :", student["marks"])

        print("Average :", student["average"])


#Search student
def search_student():

    roll = input_integer("Enter Roll Number : ")

    student = get_student(roll)

    if student is None:

        print("Student Not Found.")

    else:

        print(student) 

#Update Student
def update_student():

    global is_data_modified

    roll = input_integer("Enter Roll Number : ")

    student = get_student(roll)

    if student is None:

        print("Student Not Found.")

        return

    student["name"] = input_string("New Name : ")

    student["age"] = input_integer("New Age : ")

    student["gender"] = input_gender()

    marks = []

    for i in range(3):

        marks.append(input_integer(f"Subject {i+1} Marks : "))

    student["marks"] = marks

    student["average"] = calculate_average(marks)

    is_data_modified = True

    print("Student Updated.")


#Delete Student
def delete_student():

    global is_data_modified

    roll = input_integer("Enter Roll Number : ")

    student = get_student(roll)

    if student is None:

        print("Student Not Found.")

        return

    students.remove(student)

    is_data_modified = True

    print("Student Deleted.")