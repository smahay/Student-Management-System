import pandas as pd;  # Importing necessary libraries 
import sys;  # Importing sys library 
import csv;  # Importing csv library 

# Paths to CSV files, also CHANGE the DIRECTORY PLEASE WHEN YOU GRADE THIS!
STUDENT_DATA_PATH = "C:\\Users\\shiva\\Downloads\\CSCI23000Computing\\CSCI23000Labs\\student_info.csv";
ADMIN_DATA_PATH = "C:\\Users\\shiva\\Downloads\\CSCI23000Computing\\CSCI23000Labs\\admin.csv";
COURSE_DATA_PATH = "C:\\Users\\shiva\\Downloads\\CSCI23000Computing\\CSCI23000Labs\\course.csv";
COURSE_TITLE_DATA_PATH = "C:\\Users\\shiva\\Downloads\\CSCI23000Computing\\CSCI23000Labs\\course_title.csv";

# Defining the admin module class
class admin_Module:
    def __init__(self):
        # Initializing variables and reading CSV files into DataFrames
        self.admin_csv_file = pd.read_csv(ADMIN_DATA_PATH);
        self.student_info_file = pd.read_csv(STUDENT_DATA_PATH);
        self.course_title_file = pd.read_csv(COURSE_DATA_PATH);
        self.admin_login_count = 0;  # Counter for login attempts
        
    def admin_login(self):
        # Handling the admin login process
        while self.admin_login_count<5:
            admin_user_name = input("Type in username with correct spacing: ").strip().lower();
            admin_user_name_match = self.admin_csv_file["username"] == admin_user_name;
            
            if any(admin_user_name_match):
                admin_password = input("Type in password with correct spacing: ").strip().lower();
                admin_password_match = self.admin_csv_file["password"] == admin_password;
                admin_login_result = self.admin_csv_file[admin_user_name_match & admin_password_match];
                
                if not admin_login_result.empty:
                    print("------Login successful!------\n");
                    return True;  # Return True for successful login
                else:
                    self.admin_login_count += 1;
                    print("------Invalid password. Please try again.------");
                    print(f"------You have failed to login {self.admin_login_count} time(s) in a row.------");
            else:
                self.admin_login_count += 1;
                print("------Username not found. Please try again.------");
                print(f"------You have failed to login {self.admin_login_count} time(s) in a row.------");

            if self.admin_login_count > 4:
                print("------The program is being exited.------");
                sys.exit();

        return False;  # Return False for unsuccessful login
    
    # Displaying the main menu options
    def admin_main_menu(self):
        print("\n------Welcome to the main menu!------\n");
        print("Option 1: Add an Admin Account!");
        print("Option 2: Add a Student Account!");
        print("Option 3: Add a Course!");
        print("Option 4: Look up Student Information!");
        print("Option 5: Look up Course Information!");
        print("Option 6: Search up Enrollment!");
        print("Option 7: Exit Program!");
        
    # Prompting the user for their choice from the menu
    def admin_user_choice(self):
        while True:
            try:
                admin_choice = int(input("Enter your choice (1-7): "));
                if 1 <= admin_choice <= 7:
                    return admin_choice;
                else:
                        print("Please enter a valid option (1-7).");
            except ValueError:
                print("\nInvalid input. Please enter a number.\n");
                
    # Adding a new admin account
    def add_admin_account(self):
        new_admin_username = input("What is the username you want to add? ").strip().lower();
        new_admin_password = input("What is the password you want to add? ").strip().lower();
        admin_fields_to_add = [new_admin_username, new_admin_password];
    
    

        while True:
            try:        
                if not new_admin_username or not new_admin_password:
                    print("\nUsername and password cannot be empty. Please provide valid inputs.\n");
                else:
                    if new_admin_username in self.admin_csv_file['username'].str.strip().values:
                        print("\nCannot add the username because it is not unique!\n");
                    else:
                        with open(ADMIN_DATA_PATH, "a", newline="") as admin_adder:
                            admin_writer = csv.writer(admin_adder);
                            admin_writer.writerow(admin_fields_to_add);
                            print("\nA new admin has been added!\n");
                break;  # Break out of the loop after attempting the addition
            except Exception:
                print(f"An error occurred: {Exception}");
    
    # Adding a new student account
    def add_student_account(self):
        new_student_fname = input("What is the first name of the student? ").strip().lower();
        new_student_lname = input("What is the last name of the student? ").strip().lower();
        new_student_username = input("What is the username you want to add? ").strip().lower();
        new_student_password = input("What is the password you want to add? ").strip().lower();
        student_fields_to_add = [new_student_fname, new_student_lname, new_student_username, new_student_password];

        while True:
            try:
                if not new_student_username or not new_student_password:
                    print("\nUsername and password cannot be empty. Please provide valid inputs.\n");
                else:
                    if new_student_username in self.student_info_file["username"].values:
                        print("\nCannot have the same username because it is not unique!\n");
                    else:
                        with open(STUDENT_DATA_PATH, "a", newline="") as student_adder:
                            student_writer = csv.writer(student_adder);
                            student_writer.writerow(student_fields_to_add);
                            print("\nA new student has been added!\n");
                break;
            except Exception:
                print(f"An error occurred: {Exception}");
                
    # Adding a new course
    def add_course(self):
        new_course = input("What is the name of the course? ").strip().lower();
        new_course_number = input("What is the number of the course? ").strip().lower();
        course_fields_to_add = [new_course, new_course_number];

        while True:
            try:
                if not new_course or not new_course_number:
                    print("\nYou cannot have an empty response, try again!\n");
                else:
                    if new_course in self.course_title_file["course_title"].values:
                        print("\nCannot have the same course name because it is not unique!\n");
                    else:
                        with open(COURSE_TITLE_DATA_PATH, "a", newline="") as course_adder:
                            course_csv_writer = csv.writer(course_adder);
                            course_csv_writer.writerow(course_fields_to_add);
                            print("\nA new course has been added!\n");
                break;
            except Exception as e:
                print(f"An error occurred: {e}");
    
    # Looking up student information
    def look_up_student_info(self):
        student_search = input("What is the student you are searching for? ").strip().lower();
        student_result = self.student_info_file[self.student_info_file["firstName"].str.lower() == student_search];

        if not student_result.empty:
            print(student_result);
        else:
            print("\nThe student is not in the database!\n");
    
    # Looking up course information
    def look_up_course_info(self):
        course_name_search = input("What is the course you are searching for? ").strip();
        course_result = self.course_title_file[self.course_title_file["course_title"].str.lower() == course_name_search];

        if not course_result.empty:
            print(course_result);
        else:
            print("\nThis course doesn't exist in the database!\n");
    
    # Looking up enrolled students in each course
    def look_up_enrolled_students_in_each_course(self):
        print("---- Welcome to Enrollment Checker ----");
        enrollment_search = input("What is your username? ").strip().lower();

        course_file = pd.read_csv(COURSE_DATA_PATH);
        course_file['studentUserName'] = course_file['studentUserName'].astype(str);
        course_file['courseNumber'] = course_file['courseNumber'].astype(str);

        enrollment_by_username = course_file[course_file['studentUserName'].str.strip().str.lower() == enrollment_search];
        enrollment_by_course = course_file[course_file['courseNumber'].str.strip().str.lower() == enrollment_search];

        enrollment_result = pd.concat([enrollment_by_username, enrollment_by_course]);

        if not enrollment_result.empty:
            print(enrollment_result);
        else:
            print("\nYou are not enrolled in any classes!\n");
            
    # Exiting the program
    def admin_exit_program(self):
        print("You have exited the program!");
        sys.exit();
    
    # Running the admin module functions
    def run_admin_module(self):
        if self.admin_login()==True:
            self.admin_main_menu();
            user_option = self.admin_user_choice();

            while user_option != 7:
                if user_option == 1:
                    self.add_admin_account();
                elif user_option == 2:
                    self.add_student_account();
                elif user_option == 3:
                    self.add_course();
                elif user_option == 4:
                    self.look_up_student_info();
                elif user_option == 5:
                    self.look_up_course_info();
                elif user_option == 6:
                    self.look_up_enrolled_students_in_each_course();
                else:
                    print("Invalid option selected.");

                self.admin_main_menu();
                user_option = self.admin_user_choice();

            self.admin_exit_program();
    pass  # Placeholder to avoid syntax errors; consider removing it if unnecessary