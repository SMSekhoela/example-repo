class Course:
    # Class attribute for the course name
    name = "Fundamentals of Computer Science"

    # Class attribute for the contact website
    contact_website = "www.hyperiondev.com"

    # Class attribute for the head office location 
    head_office_location = "Cape Town, South Africa"

    # Method to display contact details
    def contact_details(self):
        print("Please contact us by visiting", self.contact_website)

    # Method to display head office details
    def head_office_details(self):
        print("Our head office is located in", self.head_office_location)

    # A subclass (OOPCourse) that inherits from the Course class
class OOPCourse(Course):
    # Constructor that initializes the description and trainer attributes
    def __init__(self, description, trainer):
        self.description = description
        self.trainer = trainer

    # Method to display course details
    def trainer_details(self):
        print("This course is taught by", self.trainer)
        print("Course Description:", self.description)
    
    # Method to display the course ID from the OOPCourse class
    def course_id(self):
        print("Course ID: #12345")

    # An object of the OOPCourse class is created and the methods are called 
    # to display the details
course_1 = OOPCourse("OOP Fundamentals", "Mr Anon A. Mouse")
course_1.contact_details()
course_1.trainer_details()
course_1.course_id()

course = Course()
course.head_office_details()
