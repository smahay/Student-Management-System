import sys;  # Importing sys module
from admin_module import admin_Module  # Importing the admin module class
from student_module import student_Module  # Importing the student module class

# Paths to CSV files, also CHANGE the DIRECTORY WHEN YOU GRADE THIS!
STUDENT_DATA_PATH = "C:\\Users\\shiva\\Downloads\\CSCI23000Computing\\CSCI23000Labs\\student_info.csv";
ADMIN_DATA_PATH = "C:\\Users\\shiva\\Downloads\\CSCI23000Computing\\CSCI23000Labs\\admin.csv";
COURSE_DATA_PATH = "C:\\Users\\shiva\\Downloads\\CSCI23000Computing\\CSCI23000Labs\\course.csv";
COURSE_TITLE_DATA_PATH = "C:\\Users\\shiva\\Downloads\\CSCI23000Computing\\CSCI23000Labs\\course_title.csv";

# Main module class definition
class main_module:
    def __init__(self):
        pass;  # Empty initializer
    
    # Starting the system and prompting for module access
    def start_system(self):
        print("Welcome to the System!");
        print("Which module do you want to access?");
        print("Option 1: Admin Module");
        print("Option 2: Student Module");
        print("Option 3: Exit Program");
        
        main_module_choice = self.get_user_choice();  # Get user's choice
        if main_module_choice == 1:
            self.run_admin_module();  # Start admin module
        elif main_module_choice == 2:
            self.run_student_module();  # Start student module
        elif main_module_choice == 3:
            print("Exiting program.");
            sys.exit();  # Exit the program
        else:
            print("Invalid choice. Please select again.");
            self.start_system();  # If an invalid choice is entered, restart the system

    # Get user choice
    def get_user_choice(self):
        while True:
            try:
                main_module_choice = int(input("Enter your choice (1-3): "));
                if 1 <= main_module_choice <= 3:
                    return main_module_choice;
                else:
                    print("Please enter a valid option (1-3).");
            except ValueError:
                print("\nInvalid input. Please enter a number.\n");
    
    # Running the admin module
    def run_admin_module(self):
        admin_module = admin_Module();  # Instantiate admin module
        admin_module.run_admin_module();  # Run admin module

    # Running the student module
    def run_student_module(self):
        run_student_module = student_Module();  # Instantiate student module
        run_student_module.run_student_module();  # Run student module
    pass  # Placeholder to avoid syntax errors; consider removing it if unnecessary

# Instantiate and start the main_module
main_system = main_module()
main_system.start_system()  # Start the system