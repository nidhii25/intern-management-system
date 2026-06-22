class Person:

    def __init__(self, name):
        self.name = name

    def display_person(self):
        print(f"Person Name: {self.name}")

class Employee:

    def __init__(self, employee_id):
        self.employee_id = employee_id

    def display_employee(self):
        print(f"Employee ID: {self.employee_id}")

class Mentor:

    def __init__(self, specialization):
        self.specialization = specialization

    def display_mentor(self):
        print(f"Specialization: {self.specialization}")

class TESRECOMentor(Person, Employee, Mentor):

    def __init__(self, name, employee_id, specialization):

        Person.__init__(self, name)
        Employee.__init__(self, employee_id)
        Mentor.__init__(self, specialization)

    def display_details(self):
        self.display_person()
        self.display_employee()
        self.display_mentor()

mentor = TESRECOMentor(
    "Nidhi",
    101,
    "Machine Learning"
)

mentor.display_details()
print(TESRECOMentor.__mro__)