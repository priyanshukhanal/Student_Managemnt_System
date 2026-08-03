students = []

is_data_modified = False

#Input Integer
def input_integer(message):

    while True:

        try:

            number = int(input(message))
            return number

        except ValueError:

            print("Please enter a valid number.")

#Input String 
def input_string(message):

    while True:

        value = input(message).strip()

        if value != "":
            return value

        print("Input cannot be empty.")

#Input Gender
def input_gender():

    while True:

        gender = input("Gender (Male/Female): ").capitalize()

        if gender == "Male" or gender == "Female":
            return gender

        print("Please enter Male or Female.")

#Average
def calculate_average(marks):

    return sum(marks) / len(marks)


# Roll Exists
def roll_exists(roll):

    for student in students:

        if student["roll"] == roll:
            return True

    return False

def get_student(roll):

    for student in students:

        if student["roll"] == roll:
            return student

    return None