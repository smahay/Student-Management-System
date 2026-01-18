import pandas as pd;  # Importing necessary libraries
import sys;  # Importing sys library

# Paths to CSV files, also CHANGE the DIRECTORY PLEASE WHEN YOU GRADE THIS PLEASE!
STUDENT_DATA_PATH = "C:\\Users\\shiva\\Downloads\\CSCI23000Computing\\CSCI23000Labs\\student_info.csv";
ADMIN_DATA_PATH = "C:\\Users\\shiva\\Downloads\\CSCI23000Computing\\CSCI23000Labs\\admin.csv";
COURSE_DATA_PATH = "C:\\Users\\shiva\\Downloads\\CSCI23000Computing\\CSCI23000Labs\\course.csv";
COURSE_TITLE_DATA_PATH = "C:\\Users\\shiva\\Downloads\\CSCI23000Computing\\CSCI23000Labs\\course_title.csv";

# Defining the student module class
class student_Module:
    def __init__(self):
        self.student_login_count = 0;  # Counter for login attempts
        self.student_info_file = pd.read_csv(STUDENT_DATA_PATH);  # Reading student info CSV file into DataFrame

    def student_login(self):
        # Handling the student login process
        while self.student_login_count < 5:
            student_username = input("Type in username with correct spacing: ").strip().lower();
            student_username_match = self.student_info_file["username"] == student_username;
            
            if any(student_username_match):
                student_password = input("Type in password with correct spacing: ").strip().lower();
                student_password_match = self.student_info_file["password"] == student_password;
                student_login_result = self.student_info_file[student_username_match & student_password_match];
                
                if not student_login_result.empty:
                    print("Login successful!\n")
                    return True;  # Return True for successful login
                else:
                    self.student_login_count += 1;
                    print("Invalid password. Please try again.");
                    print(f"You have failed to login {self.student_login_count} time(s) in a row.");
            else:
                self.student_login_count += 1;
                print("Username not found. Please try again.");
                print(f"You have failed to login {self.student_login_count} time(s) in a row.");

            if self.student_login_count > 4:
                print("The program is being exited.");
                sys.exit();

        return False;  # Return False for unsuccessful login

    # Displaying the student main menu
    def student_main_menu(self):
        print("Welcome to the main menu!");
        print("Option 1: Look up enrollment status!");
        print("Option 2: Exit Program!");

    # Prompting the user for their choice from the menu
    def student_get_user_choice(self):
        while True:
            try:
                student_get_user_choice = int(input("Enter your choice (1-2): "));
                if 1 <= student_get_user_choice <= 2:
                    return student_get_user_choice;
                else:
                    print("Please enter a valid option (1-2).");
            except ValueError:
                print("\nInvalid input. Please enter a number.\n");

    # Looking up enrollment status based on username
    def look_up_enrollment_status(self):
        enrollment_search = input("What is your username?: ").strip().lower();
        course_file = pd.read_csv(COURSE_DATA_PATH);
        course_file['studentUserName'] = course_file['studentUserName'].astype(str);
        course_file['courseNumber'] = course_file['courseNumber'].astype(str);

        enrollment_by_username = course_file[course_file['studentUserName'].str.strip().str.lower() == enrollment_search];
        enrollment_by_course = course_file[course_file['courseNumber'].str.strip().str.lower() == enrollment_search];

        enrollment_result = pd.concat([enrollment_by_username, enrollment_by_course]);

        if not enrollment_result.empty:
            print(enrollment_result);
        else:
            print("\n------You are not enrolled in any classes!------\n");

    # Exiting the program
    def student_exit_program(self):
        print("------You have exited the program!------");
        sys.exit();

    # Running the student module functions
    def run_student_module(self):
        if self.student_login():
            self.student_main_menu();
            user_option = self.student_get_user_choice();

            while user_option != 2:
                if user_option == 1:
                    self.look_up_enrollment_status();
                elif user_option == 2:
                    self.student_exit_program();
                else:
                    print("Invalid option selected.");

                self.student_main_menu();
                user_option = self.student_get_user_choice();
       
    pass;  # Placeholder to avoid syntax errors