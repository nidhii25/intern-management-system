class InvalidEmailError(Exception):
    """Raised when the provided email format is invalid."""
    def __init__(self, email, message="Invalid email format provided"):
        self.email = email
        self.message = f"{message}: {email}"
        super().__init__(self.message)

class InvalidDurationError(Exception):
    """Raised when the internship duration is not within valid limits."""
    def __init__(self, duration, message="Duration must be between 1 and 12 months"):
        self.duration = duration
        self.message = f"{message}. Provided: {duration}"
        super().__init__(self.message)