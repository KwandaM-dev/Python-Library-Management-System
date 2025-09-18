class Resource:
    """
    Resource class is a Base Class.
    ATTRIBUTES :
         title (str) : title of the resource
         resource_id (str) : id of the resource
         is_available (boolean) : availability status of the resource
    """

    def __init__(self, title, resource_id):
        ## Initialization of the attributes
        self.title = title
        self.resource_id = resource_id
        self.is_available = True  # Default to available

    def get_details(self):
        """
        return basic details of the resource
        Returns:
            str : formatted string details of the resource
        """
        status = "available" if self.is_available else "unavailable"
        return f"Title: {self.title}\nID: {self.resource_id}\nStatus: {status}"

    def checkout(self):
        """
        Marks the resource as unavailable if available.
        Returns True if successful, False otherwise
        """
        if self.is_available:
            self.is_available = False
            return True
        return False

    def checkin(self):
        """
        Marks the resource as available
        """
        self.is_available = True


class Book(Resource):
    """
    Book class is a subclass.
    it represents the Resource class.

    ATTRIBUTES :
    title (str) : title of the book
    resource_id (str) : unique identifier
    author_name (str) : author name
    isbn (str) : ISBN
    genre (str) : genre of the book
    """

    def __init__(self, title, resource_id, author_name, isbn, genre):
        """
        Initialization a book instances
        """
        super().__init__(title, resource_id)  # Fixed: Added parentheses
        self.author_name = author_name
        self.isbn = isbn
        self.genre = genre

    def get_details(self):
        """
        return basic details of the book
        :return:
            formatted string details of the book
        """
        base_details = super().get_details()
        return (f"{base_details}\n"
                "Type: Book\n"
                f"Author: {self.author_name}\n"
                f"ISBN: {self.isbn}\n"
                f"Genre: {self.genre}")


class Magazine(Resource):
    """
    Magazine class is a subclass.
    it represents the Resource class.
    ATTRIBUTES :
    issue_number (str) : issue number of the magazine
    publisher (str) : publisher of the magazine
    published_date (str) : published date of the magazine
    """

    def __init__(self, title, resource_id, issue_number, publisher, published_date):
        """
        Initialization a magazine instances
        """
        super().__init__(title, resource_id)  # Fixed: Added parentheses
        self.issue_number = issue_number
        self.publisher = publisher
        self.published_date = published_date

    def get_details(self):
        """
        return basic details of the magazine
        :return:
        formatted string details of the magazine
        """
        magazine_details = super().get_details()  # Fixed: Added parentheses
        return (f"{magazine_details}\n"
                "Type: Magazine\n"
                f"Issue: {self.issue_number}\n"
                f"Publisher: {self.publisher}\n"
                f"Published Date: {self.published_date}")


class DVD(Resource):
    """
    DVD class is a subclass.
    it represents the resources of the DVD class.

    ATTRIBUTES :
    title (str) : title of the DVD
    resource_id (str) : unique identifier
    director (str) : Director of the DVD
    duration (str) : duration of the DVD
    release_year (str) : release year of the DVD
    """

    def __init__(self, title, resource_id, director, duration, release_year):
        """
        Initialization a DVD instances
        """
        super().__init__(title, resource_id)  # Fixed: Added parentheses
        self.director = director
        self.duration = duration
        self.release_year = release_year

    def get_details(self):
        """
        return basic details of the DVD
        :return:
        formatted string details of the DVD
        """
        dvd_details = super().get_details()
        return (f"{dvd_details}\n"
                "Type: DVD\n"
                f"Director: {self.director}\n"
                f"Duration: {self.duration}\n"
                f"Release Year: {self.release_year}")


class DigitalMedia(Resource):
    """
    DigitalMedia class is a subclass.
    it represents the resources of the DigitalMedia class.
    ATTRIBUTES :
    title (str) : title of the DigitalMedia
    resource_id (str) : unique identifier
    file_format (str) : format of the digital file
    file_size (str) : size of the digital file
    file_access_link (str) : URL or access path to the digital resource
    """

    def __init__(self, title, resource_id, file_format, file_size, file_access_link):
        """
        Initialization a DigitalMedia instances
        """
        super().__init__(title, resource_id)  # Fixed: Added parentheses
        self.file_format = file_format
        self.file_size = file_size
        self.file_access_link = file_access_link

    def get_details(self):
        digital_media_details = super().get_details()  # Fixed: Added parentheses
        return (f"{digital_media_details}\n"
                "Type: Digital Media\n"
                f"Format: {self.file_format}\n"
                f"File Size: {self.file_size}\n"
                f"Access Link: {self.file_access_link}")


class User:
    """
    Base Class that represents a Library user
    ATTRIBUTES :
    name (str) : name of the user
    user_id(str) : unique identifier of the user
    borrowed_items (list) : list of items borrowed by the user
    """

    def __init__(self, name, user_id):
        """
        Initialization a User instances
        """
        self.name = name
        self.user_id = user_id
        self.borrowed_items = []  # Fixed: Initialize as empty list

    def get_details(self):
        """
        return basic details of the user
        :return:
        formatted string details of the user
        """
        return (f"Name: {self.name}\n"
                f"ID: {self.user_id}\n"
                f"Items Borrowed: {len(self.borrowed_items)}")

    def borrow_resource(self, resource):
        """
        Allows user to borrow a resource
        :param resource: the resource to borrow
        :return: bool: true if the resource was borrowed successfully else false
        """
        if resource.checkout():  # Fixed: Call checkout method
            self.borrowed_items.append(resource)
            return True
        return False

    def return_resource(self, resource):  # Fixed: Changed method name and parameter
        """
        Allows user to return a resource
        :param resource: the resource to return
        :return: bool: true if the resource was returned successfully else false
        """
        if resource in self.borrowed_items:
            resource.checkin()  # Fixed: Call checkin method
            self.borrowed_items.remove(resource)
            return True
        return False


class Student(User):
    """
    Student class is a subclass.
    it represents the user as a student.
    ATTRIBUTES :
    student_id (str) : unique identifier of the student
    course(str) : course of the student
    """

    def __init__(self, name, user_id, student_id, course):
        super().__init__(name, user_id)  # Fixed: Added parentheses
        self.student_id = student_id
        self.course = course

    def get_details(self):
        """
        return basic details of the student
        :return:
        formatted string details of the student
        """
        base_details = super().get_details()
        return (f"{base_details}\n"
                "Type: Student\n"
                f"Student ID: {self.student_id}\n"
                f"Course: {self.course}")


class Staff(User):
    """
    Staff class is a subclass.
    it represents the user as a staff.

    ATTRIBUTES :
    staff_id (str) : unique identifier of the staff
    department(str) : Department of the staff
    """

    def __init__(self, name, user_id, staff_id, department):
        """
        Initialization a Staff instances
        """
        super().__init__(name, user_id)  # Fixed: Added parentheses
        self.staff_id = staff_id
        self.department = department

    def get_details(self):
        """
        return basic details of the staff
        :return:
        formatted string details of the staff
        """
        base_details = super().get_details()  # Fixed: Added parentheses
        return (f"{base_details}\n"
                "Type: Staff\n"
                f"Staff ID: {self.staff_id}\n"
                f"Department: {self.department}")


class Library:
    """
    Library class that manages resources and users.

    ATTRIBUTES :
    resources (list) : list of resources
    users (list) : list of users
    """

    def __init__(self):
        """
        Initialization a Library instances
        """
        self.resources = []
        self.users = []

    def add_resource(self, resource):
        """
        Add a resource to the library
        :param resource: resource to add
        """
        self.resources.append(resource)

    def add_user(self, user):
        """
        Add a user to the library
        :param user: user to add
        """
        self.users.append(user)

    def find_resource_by_title(self, title):
        """
        find resource by title (case-insensitive partial match)
        :param title: title to search for
        :return: list of matching resources
        """
        return [resource for resource in self.resources
                if title.lower() in resource.title.lower()]

    def find_resource_by_author(self, author):
        """
        Find resource by author (case-insensitive partial match)
        :param author: author to search for
        :return: returns the list of matching books
        """
        return [resource for resource in self.resources
                if isinstance(resource, Book) and author.lower() in resource.author_name.lower()]

    def find_user_by_id(self, user_id):
        """
        Find user by id
        :param user_id: user ID to search for
        :return: returns user match or none
        """
        for user in self.users:
            if user.user_id == user_id:
                return user
        return None

    def list_all_resources(self):  # Fixed: Corrected method name
        """
        Prints details of all resources
        """
        print("\n=== ALL LIBRARY RESOURCES ===")
        for resource in self.resources:
            print(resource.get_details())
            print("-" * 40)

    def list_all_users(self):
        """
        Prints details of all users
        """
        print("\n=== ALL REGISTERED USERS ===")
        for user in self.users:
            print(user.get_details())
            print("-" * 40)


def main():
    """
    main function to demonstrate the library management system.
    Create sample resources and users and demonstrates functionality.
    """

    # Create library instance
    library = Library()

    # Create sample resources
    book1 = Book("Python Programming", "B001", "Will Smith", "978-0123456789", "Programming")
    book2 = Book("Data Structures", "B002", "Joyne Wenberg", "978-0987654321", "Computer Science")
    magazine1 = Magazine("National Geographic", "M001", "Vol. 145 No. 2", "National Geographic Society", "March 2025")
    dvd1 = DVD("The Python Documentary", "D001", "Alice Johnson", "120 minutes", "2023")
    digital1 = DigitalMedia("Python Tutorial", "DM001", "MP4", "2.5GB", "https://example.com/python-tutorial")

    # Add resources to the Library
    library.add_resource(book1)
    library.add_resource(book2)
    library.add_resource(magazine1)
    library.add_resource(dvd1)
    library.add_resource(digital1)

    # Create sample users
    student1 = Student("Mark Florida", "U001", "S45367", "Computer Science")
    staff1 = Staff("Annie", "U002", "R12856", "Mathematics Department")

    # Add users to the Library
    library.add_user(student1)
    library.add_user(staff1)

    # Demonstrate functionality
    print("=== LIBRARY MANAGEMENT SYSTEM DEMONSTRATION ===\n")

    # Display all resources
    library.list_all_resources()

    # Display all users
    library.list_all_users()

    # Demonstrate borrowing process
    print("\n=== BORROWING PROCESS ===")
    if student1.borrow_resource(book1):
        print(f"{student1.name} successfully borrowed '{book1.title}'")
    else:
        print(f"Could not borrow '{book1.title}'")

    # Show updated resource status
    print(f"\nUpdated status of '{book1.title}':")
    print(book1.get_details())

    # Show updated user details
    print(f"\nUpdated details for {student1.name}:")
    print(student1.get_details())

    # Demonstrate search functionality
    print("\n=== SEARCH FUNCTIONALITY ===")
    print("Searching for resources with 'Python' in title:")
    python_resources = library.find_resource_by_title("Python")
    for resource in python_resources:
        print(f"- {resource.title} (ID: {resource.resource_id})")

    print("\nSearching for books by 'Will Smith':")
    will_smith_resources = library.find_resource_by_author("Will Smith")
    for book in will_smith_resources:
        print(f"- {book.title} by {book.author_name}")

    # Demonstrate returning process
    print("\n=== RETURNING PROCESS ===")
    if student1.return_resource(book1):
        print(f"{student1.name} successfully returned '{book1.title}'")

    # Show final status
    print(f"\nFinal status of '{book1.title}':")
    print(book1.get_details())
    print(f"\nFinal details for {student1.name}:")
    print(student1.get_details())


if __name__ == "__main__":
    main()