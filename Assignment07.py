# ---------------------------------------------------------------------------#
# Title: Assignment07
# Desc: This assignment demonstrates using data classes
#              with structured error handling
# Change Log: (Who, When, What)
#   CatherineJ,11/25/2025,Created Script
# ---------------------------------------------------------------------------#
import json
import _io

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
FILE_NAME: str = "Enrollments.json"

# Define the Data Variables
students: list = []  # a table of student data
menu_choice: str  # Hold the choice made by the user.


# Create a Person Class
class Person:
    """
    A data class that represents a person
    Change Log: (Who, When, What)
        CatherineJ, 11/25/2025, Created Class
        CatherineJ, 11/25/2025, Added the constructor
        CatherineJ, 11/25/2025, Added getters and setters
    """

    # Add first_name and last_name properties to the constructor
    def __init__(self,first_name: str = "", last_name: str = ""):
        self.first_name = first_name
        self.last_name = last_name

    # Create a getter and setter for the first_name property
    @property
    def first_name(self):
        return self.__first_name

    @first_name.setter
    def first_name(self, value: str):
        if value.isalpha() or value == "":
            self.__first_name = value
        else:
            raise ValueError ("The first name must be alphabetic!")

    # Create a getter and setter for the last_name property
    @property
    def last_name(self):
        return self.__last_name
    @last_name.setter
    def last_name(self, value: str):
        if value.isalpha() or value == "":
            self.__last_name = value
        else:
            raise ValueError ("The last name must be alphabetic!")

    # Override the __str__() method to return Person data
    def __str__(self):
        return f"{self.first_name},{self.last_name}"

# Create a Student class that inherits from the Person class
class Student(Person):
    """
    A data class that represents a student
    Change Log: (Who, When, What)
        CatherineJ, 11/25/2025, Created Class
        CatherineJ, 11/25/2025, Added the Constructor
        CatherineJ, 11/25/2025, Added getters and setters
    """
    # call to the Person constructor and pass it the first_name and last_name data
    def __init__(self, first_name: str="", last_name: str="", course_name: str=""):
        super().__init__(first_name = first_name, last_name = last_name)
        # add an assignment to the course_name property using the course_name parameter
        self.course_name = course_name

    # add the getter for course_name
    @property
    def course_name(self):
        return self.__course_name

    # add the setter for course_name
    @course_name.setter
    def course_name(self, value: str):
        self.__course_name = value

    # Override the __str__() method to return the Student data
    def __str__(self):
        return f"{self.first_name},{self.last_name},{self.course_name}"


# Processing --------------------------------------- #
class FileProcessor:
    """
        A collection of processing layer functions that work with JSON files
        Change Log: (Who, When, What)
            CatherineJ, 11/25/2025, Created Class
            CatherineJ, 11/25/2025, Added the read_data_from_file function
            CatherineJ, 11/25/2025, Added the write_data_to_file function
        """
    @staticmethod
    def read_data_from_file(file_name: str):
        """ This function reads data from a json file and loads it into a list of dictionary rows
             then returns the list filled with student data.
        Change log: (Who, When, What)
            CatherineJ, 11/25/2025, Created Function
        :param file_name: string data with name of file to read from
        :return student_objects: The list of student objects
        """
        file = _io.TextIOWrapper
        student_objects: list = []
        try:
            # Get a list of dictionary rows from the data file
            file = open(file_name, "r")
            json_students = json.load(file)

            # Convert the list of dictionary rows into a list of Student objects
            for student_dict in json_students:
                student_obj= Student(first_name = student_dict["FirstName"],
                                     last_name = student_dict["LastName"],
                                     course_name = student_dict["CourseName"])
                student_objects.append(student_obj)

            file.close()

        except Exception as e:
            IO.output_message(message="Error: There was a problem with reading the file.", error=e)

        finally:
            if not file.closed:
                file.close()

        return student_objects

    @staticmethod
    def write_data_to_file(file_name: str, student_objects: list):
        """ This function writes the list of student objects to a json file
        Change Log: (Who, When, What)
            CatherineJ, 11/25/2025, Created Function
        :param file_name: string data with name of file to write to
        :param student_objects: list of student objects to be writen to the file
        :return: None
        """
        file = _io.TextIOWrapper
        jason_students: list = []
        try:
            # Convert Student objects into dictionaries
            for student_obj in student_objects:
                student_dict = {"FirstName":student_obj.first_name,
                                "LastName":student_obj.last_name,
                                "CourseName":student_obj.course_name}
                jason_students.append(student_dict)

            file = open(file_name, "w")
            json.dump(jason_students, file, indent=4)
            file.close()
            if student_objects:
                IO.output_message(message="The following data has been written to the file.")
                IO.output_student_and_course_names(student_objects=student_objects)
                #print("-" * 50)
            else:
                IO.output_message(message="No student has been registered yet. So no data is written to file.")
        except Exception as e:
            message = "Error: There was a problem with writing to the file.\n"
            message += "Please check that the file is open by another program."
            IO.output_message(message=message,error=e)
        finally:
            if not file.closed:
                file.close()


# Presentation --------------------------------------- #
class IO:
    """
    A collection of presentation layer functions that manage user input and output

    Change Log: (Who, When, What)
        CatherineJ, 11/25/2025, Created Class
        CatherineJ, 11/25/2025, Added the output_message function
        CatherineJ, 11/25/2025, Added the output_menu function
        CatherineJ, 11/25/2025, Added the input_menu_choice function
        CatherineJ, 11/25/2025, Added the output_student_and_course_names function
        CatherineJ, 11/25/2025, Added the input_student_data function
    """

    @staticmethod
    def output_message(message: str, error: Exception = None):
        """ This function displays messages to the user
        Change Log: (Who, When, What)
            CatherineJ, 11/25/2025, Created Function
        :param message: The message to display
        :param error: The error to display, which is optional
        :return: None
        """
        #print(message, end="\n")
        print(message)

        if error is not None:
            print("-- Technical Error Message -- ")
            print(error, error.__doc__, type(error), sep='\n')

    @staticmethod
    def output_menu(menu: str):
        """ This function displays the menu options to the user
        Change Log: (Who, When, What)
            CatherineJ, 11/25/2025, Created function
        :param menu: The memu to display
        :return: None
        """
        print()  # Adding extra space to make it look nicer.
        print(menu)
        print()  # Adding extra space to make it look nicer.

    @staticmethod
    def input_menu_choice():
        """ This function gets a menu choice from the user
        Change Log: (Who, When, What)
            CatherineJ, 11/25/2025, Created Function
        :return choice: The user's choice
        """
        choice = "0"
        try:
            choice = input("Enter your menu choice number: ")
            if choice not in ("1","2","3","4"):  # Note these are strings
                raise Exception("Please, choose only 1, 2, 3, or 4")
        except Exception as e:
            IO.output_message(e.__str__())  # Not passing e to avoid the technical message

        return choice

    @staticmethod
    def output_student_and_course_names(student_objects: list):
        """ This function displays the student and course names to the user
        Change Log: (Who, When, What)
            CatherineJ, 11/25/2025, Created Function
        :param student_objects: list of student objects to be displayed
        :return: None
        """

        print("-" * 50)
        if student_objects:
            for student in student_objects:
                # TODO Add code to access Student object data instead of dictionary data
                print(f'Student {student.first_name} '
                      f'{student.last_name} is enrolled in {student.course_name}')
        else:
            IO.output_message("Currently, no student has been registered yet.")

    @staticmethod
    def input_student_data(student_objects: list):
        """ This function gets the new student data from the user
        Change Log: (Who, When, What)
            CatherineJ, 11/25/2025, Created Function
        :param student_objects: The list of the current student data
        :return student_objects: The table appended with the newly entered student data
        """

        try:
            # To use a Student objects instead of a dictionary objects
            student=Student()
            student.first_name =  input("Please enter the student's first name: ")
            student.last_name = input("Please enter the student's last name: ")
            student.course_name = input("Please enter the name of the course: ")
            student_objects.append(student)
            print()
            print(f"You have registered {student.first_name} {student.last_name} for {student.course_name}.")
        except ValueError as e:
            #IO.output_message(message="One of the values was the correct type of data!", error=e)
            IO.output_message(message=str(e))

        except Exception as e:
            IO.output_message(message="Error: There was a problem with your entered data.", error=e)
        return student_objects


# Start of main body

# When the program starts, read the file data into a list of student objects (table)
# Extract the data from the file
students = FileProcessor.read_data_from_file(file_name=FILE_NAME)

# Present and Process the data
while True:

    # Present the menu of choices
    IO.output_menu(menu=MENU)
    menu_choice = IO.input_menu_choice()

    # Input user data
    if menu_choice == "1":  # This will not work if it is an integer!
        students = IO.input_student_data(student_objects=students)
        continue

    # Present the current data
    elif menu_choice == "2":
        IO.output_student_and_course_names(students)
        continue

    # Save the data to a file
    elif menu_choice == "3":
        FileProcessor.write_data_to_file(file_name=FILE_NAME, student_objects=students)
        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop
    else:
        print("Please only choose option 1, 2, or 3")

print("Program Ended")
