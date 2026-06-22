class Intern:
    def __init__(self, id, name, email, domain, duration):
        self.id = id
        self.name = name
        self.email = email
        self.domain = domain
        self.duration = duration

    def get_id(self):
        return self.id

    def get_name(self):
        return self.name

    def get_email(self):
        return self.email

    def get_domain(self):
        return self.domain

    def get_duration(self):
        return self.duration
    
    def set_id(self, id):
        self.id = id

    def set_name(self, name):
        self.name = name

    def set_email(self, email):
        self.email = email

    def set_domain(self, domain):
        self.domain = domain

    def set_duration(self, duration):
        self.duration = duration
    
    def __str__(self):
        return (
            f"Intern ID : {self.id}\n"
            f"Name      : {self.name}\n"
            f"Email     : {self.email}\n"
            f"Domain    : {self.domain}\n"
            f"Duration  : {self.duration} months"
        )