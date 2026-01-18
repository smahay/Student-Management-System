from admin_module import admin_Module;  # Importing the admin module class
from student_module import student_Module;  # Importing the student module class
from main_module import main_module;  # Importing the main module class

if __name__ == "__main__":
    main_system = main_module();  # Instantiate the main module
    main_system.start_system();  # Start the system